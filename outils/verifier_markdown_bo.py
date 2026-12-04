# Vérifie qu'un texte du BO mis en Markdown (sources/) ne change rien au texte du PDF officiel.
# Usage : python3 outils/verifier_markdown_bo.py sources/lycee/annexe1_STI2D_BO2019.md annexe.pdf
# Dépendances : pdftotext (poppler), pdfplumber.
#
# 1. Caractères : on compare, hors espaces et hors balisage Markdown, le décompte de chaque caractère
#    du Markdown et du texte du PDF (pieds de page exclus). Écarts attendus et sans effet sur le texte :
#    en-têtes de tableau répétés à chaque page (en moins), cases de niveau fusionnées recopiées (chiffres en plus),
#    tirets de coupure que pdftotext supprime (« sous-ensemble »), tirets de liste et flèches ↔ → (glyphes Symbol dans le PDF).
# 2. Segments : chaque paragraphe, élément de liste ou ligne de cellule du Markdown doit se retrouver
#    d'un seul tenant dans une extraction du PDF (sans tenir compte des espaces et des tirets).
#    Seuls les paragraphes coupés par un changement de page (notes de bas de page entre les deux) y échappent.
import sys, re, subprocess, collections, unicodedata
import pdfplumber

md = open(sys.argv[1], encoding='utf-8').read()
pdf = sys.argv[2]

def strip_md(t):
    t = re.sub(r'^>.*$', '', t, flags=re.M)                        # avertissement en tête de fichier
    t = re.sub(r'^```.*$', '', t, flags=re.M)
    t = re.sub(r'^\s*\|?(---\|)+\s*$', '', t, flags=re.M)
    t = re.sub(r'^#+ ', '', t, flags=re.M)
    t = re.sub(r'^\s*- ', '', t, flags=re.M)
    t = re.sub(r'(\d)\\\. ', r'\1. ', t)
    t = t.replace('<br>- ', ' - ').replace('<br>• ', ' ').replace('<br>', ' ')
    t = t.replace('• ', ' ').replace('**', '').replace('<sup>', '').replace('</sup>', '')
    t = re.sub(r'\[\^(\d+)\]:?', r'\1', t)
    t = t.replace('\\|', '\x00').replace('|', ' ').replace('\x00', '|')
    return t

def pdftext(mode=None):
    return subprocess.run(['pdftotext'] + ([mode] if mode else []) + [pdf, '-'], capture_output=True, text=True).stdout

def sans_pied(t):
    t = '\n'.join(l for l in t.split('\n') if not (l.strip().startswith('©') and 'education.gouv.fr' in l))
    return ''.join(ch for ch in t if not (0xF000 <= ord(ch) <= 0xF0FF))

a = collections.Counter(ch for ch in unicodedata.normalize('NFC', strip_md(md)) if not ch.isspace())
b = collections.Counter(ch for ch in unicodedata.normalize('NFC', sans_pied(pdftext())) if not ch.isspace())
print('1. Caractères  Markdown : %d   PDF : %d' % (sum(a.values()), sum(b.values())))
print('   en plus dans le Markdown :', dict(a - b))
print('   en moins dans le Markdown :', dict(b - a))

parts = [pdftext(m) for m in ('-raw', '-layout', None)]
with pdfplumber.open(pdf) as P:
    for pg in P.pages:
        for t in pg.extract_tables():
            for r in t:
                parts += [c for c in r if c]
def k(s):
    s = unicodedata.normalize('NFC', s)
    s = ''.join(ch for ch in s if not (0xF000 <= ord(ch) <= 0xF0FF))
    return re.sub(r'[\s\-–•↔→]', '', s)
big = '\x01'.join(k(p) for p in parts)
segs = []
incode = False
for line in md.split('\n'):
    if line.startswith('```'):
        incode = not incode; continue
    if incode or line.startswith('>') or not line.strip() or re.match(r'^\|?(---\|)+$', line.strip()):
        continue
    line = re.sub(r'^#+ |^\s*- ', '', line)
    line = re.sub(r'(\d)\\\. ', r'\1. ', line)
    line = line.replace('**', '').replace('<sup>', '').replace('</sup>', '')
    line = re.sub(r'\[\^(\d+)\]:?', r'\1', line)
    cells = re.split(r'(?<!\\)\|', line) if line.startswith('|') else [line]
    for c in cells:
        for piece in c.split('<br>'):
            piece = piece.replace('\\|', '|').strip()
            if len(k(piece)) >= 4:
                segs.append(piece)
bad = [s for s in segs if k(s) not in big]
print('2. Segments : %d, introuvables d’un seul tenant : %d' % (len(segs), len(bad)))
for s in bad:
    w = s.split(); i = 1
    while i <= len(w) and k(' '.join(w[:i])) in big:
        i += 1
    suite = k(' '.join(w[i - 1:])) in big
    print('   - « %s » | « %s »%s' % (' '.join(w[max(0, i - 5):i - 1]), ' '.join(w[i - 1:i + 4]),
          ' (deux morceaux retrouvés : coupure de page)' if suite else ' (À VÉRIFIER)'))
