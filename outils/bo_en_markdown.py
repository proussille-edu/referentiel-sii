# Conversion d'une annexe du BO (PDF) en Markdown : premier jet, relu et complété ensuite.
# Mots : poppler (pdftotext -bbox-layout, espacement fiable). Structure : pdfplumber (tableaux, polices, tailles).
# Usage : pdftotext -bbox-layout annexe.pdf mots.html
#         [SPLIT=1] python3 outils/bo_en_markdown.py annexe.pdf mots.html sortie.md mots.json [pages à sauter, ex. 7-12]
# SPLIT=1 : une ligne de cellule commençant par une majuscule ouvre un nouvel élément (tableaux SI).
# BOLD=1 : garde le gras dans les cellules.
# FILL=0 : ne recopie pas les cases de niveau fusionnées (utile pour la vérification).
import sys, re, json, html, collections
import pdfplumber
from xml.etree import ElementTree as ET

pdf, bbox, out, dump = sys.argv[1:5]
SKIP = set()
import os
FILL = os.environ.get('FILL', '1') == '1'
SPLIT = os.environ.get('SPLIT', '0') == '1'
BOLD = os.environ.get('BOLD', '0') == '1'
if len(sys.argv) > 5:
    a, b = map(int, sys.argv[5].split('-')); SKIP = set(range(a, b + 1))
src = open(bbox, encoding='utf-8').read()
src = re.sub(r'<!DOCTYPE[^>]*>', '', src).replace('xmlns="http://www.w3.org/1999/xhtml"', '')
root = ET.fromstring(src)
ppages = root.findall('.//page')

BULLETS = {'', '', '', '', '', '', '', '•', '▪', '', ''}

ARROWS = {'\uf0ab': '↔', '\uf0ae': '→'}
def is_bullet(t):
    if t in ARROWS: return False
    return len(t) == 1 and (t in BULLETS or 0xF000 <= ord(t) <= 0xF0FF)

P = pdfplumber.open(pdf)
doc = []  # liste d'éléments : ('line', dict) ou ('table', rows)
footnote_nums = set()

for pi, (pp, page) in enumerate(zip(ppages, P.pages)):
    if pi + 1 in SKIP:
        if not doc or doc[-1][0] != 'placeholder':
            doc.append(('placeholder', pi + 1))
        continue
    chars = page.chars
    def font_of(x0, y0, x1, y1):
        c = collections.Counter()
        for ch in chars:
            cx = (ch['x0'] + ch['x1']) / 2; cy = (ch['top'] + ch['bottom']) / 2
            if x0 - .5 <= cx <= x1 + .5 and y0 - .5 <= cy <= y1 + .5 and ch['text'].strip():
                c[(ch['fontname'].split('+')[-1], round(ch['size']))] += 1
        return c.most_common(1)[0][0] if c else ('?', 0)
    tables = page.find_tables()
    tinfo = []
    for t in tables:
        rows = []
        for r in t.rows:
            rows.append([c for c in r.cells])
        tinfo.append({'bbox': t.bbox, 'rows': rows, 'cells': [[[] for _ in r] for r in rows]})
    items = []  # (y, kind, payload)
    for line in pp.iter('line'):
        words = []
        for w in line.findall('word'):
            x0, y0, x1, y1 = (float(w.get(k)) for k in ('xMin', 'yMin', 'xMax', 'yMax'))
            words.append({'t': ARROWS.get(w.text, w.text or ''), 'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1})
        free = []
        for w in words:
            cx = (w['x0'] + w['x1']) / 2; cy = (w['y0'] + w['y1']) / 2
            placed = False
            for ti in tinfo:
                b = ti['bbox']
                if b[0] <= cx <= b[2] and b[1] <= cy <= b[3]:
                    for ri, r in enumerate(ti['rows']):
                        for ci, c in enumerate(r):
                            if c and c[0] <= cx <= c[2] and c[1] <= cy <= c[3]:
                                ti['cells'][ri][ci].append(w); placed = True; break
                        if placed: break
                    if not placed:
                        # mot dans le cadre du tableau mais hors cellule : on le garde à part
                        ti.setdefault('orphans', []).append(w); placed = True
                    break
            if not placed:
                free.append(w)
        if not free:
            continue
        for w in free:
            w['font'] = font_of(w['x0'], w['y0'], w['x1'], w['y1'])
        txt = ' '.join(w['t'] for w in free)
        if txt.startswith('©') and 'education.gouv.fr' in txt:
            continue
        items.append((free[0]['y0'], 'line', {'page': pi + 1, 'words': free,
                     'x0': free[0]['x0'], 'y0': min(w['y0'] for w in free), 'y1': max(w['y1'] for w in free)}))
    for ti in tinfo:
        rows = []
        for ri, r in enumerate(ti['rows']):
            row = []
            for ci, c in enumerate(r):
                ws = ti['cells'][ri][ci]
                for w in ws:
                    w['font'] = font_of(w['x0'], w['y0'], w['x1'], w['y1'])
                row.append(None if c is None else ws)
            rows.append(row)
        if ti.get('orphans'):
            print('ORPHELINS p.%d:' % (pi + 1), ' '.join(w['t'] for w in ti['orphans']), file=sys.stderr)
        items.append((ti['bbox'][1], 'table', {'page': pi + 1, 'rows': rows, 'boxes': ti['rows'], 'orph': ti.get('orphans', [])}))
    items.sort(key=lambda x: x[0])
    doc.extend((k, p) for _, k, p in items)

# ---- rendu ----
def is_super(w, base):
    f, s = w['font']
    return s and base and s <= base - 2

def words_text(ws):
    """Texte d'une ligne ; exposants numériques -> appel de note."""
    base = max((w['font'][1] for w in ws), default=11)
    out = []
    for w in ws:
        t = w['t']
        if is_super(w, base) and re.fullmatch(r'\d+', t):
            out.append(('fn', t))
        elif is_super(w, base):
            out.append(('sup', t))
        else:
            out.append(('w', t))
    s = ''
    for k, t in out:
        if k == 'fn':
            s += '[^%s]' % t
        elif k == 'sup':
            s += '<sup>%s</sup>' % t
        elif s.endswith(']') and re.fullmatch(r'[,.;:)]', t):
            s += t
        else:
            s += (' ' if s else '') + t
    return s

def join_lines(parts):
    s = ''
    for p in parts:
        if not s:
            s = p
        elif s.endswith('-') and not s.endswith(' -'):
            s += p
        else:
            s += ' ' + p
    return s

def esc_cell(t):
    return t.replace('|', '\\|')

def ltext(l):
    if not BOLD or not l:
        return words_text(l)
    k = 0
    while k < len(l) and 'Bold' in l[k]['font'][0]:
        k += 1
    if k == len(l):
        return '**' + words_text(l) + '**'
    if k and not re.match(r'[\-•]', l[0]['t']):
        return '**' + words_text(l[:k]) + '** ' + words_text(l[k:])
    return words_text(l)
def cell_text(ws, ncol=2):
    if not ws:
        return ''
    # regroupe en lignes
    ws = sorted(ws, key=lambda w: (w['y0'] + w['y1']) / 2)
    lines = []
    for w in ws:
        if lines:
            ly0 = min(x['y0'] for x in lines[-1]); ly1 = max(x['y1'] for x in lines[-1])
            ov = min(ly1, w['y1']) - max(ly0, w['y0'])
            if ov > 0.5 * min(ly1 - ly0, w['y1'] - w['y0']):
                lines[-1].append(w); continue
        lines.append([w])
    for l in lines:
        l.sort(key=lambda w: w['x0'])
    items = []  # paragraphes de la cellule
    for l in lines:
        if l[0]['t'] == '-' and items:
            items.append(['- ' + ltext(l[1:])])
        elif is_bullet(l[0]['t']):
            items.append(['• ' + ltext(l[1:])] if len(l) > 1 else ['•'])
        elif items and items[-1] == ['•']:
            items[-1] = ['• ' + ltext(l)]
        elif not items:
            items.append([ltext(l)])
        elif SPLIT and ncol > 1 and re.match(r'[A-ZÀ-ÖØ-Þ0-9]', l[0]['t']) and not re.search(r'[,(\-]$', items[-1][-1]) and not items[-1][-1].startswith(('•', '- ')):
            items.append([ltext(l)])
        elif SPLIT and re.search(r'[.:]$', items[-1][-1]) and re.match(r'[A-ZÀ-ÖØ-Þ]', l[0]['t']):
            items.append([ltext(l)])
        else:
            items[-1].append(ltext(l))
    return '<br>'.join(esc_cell(join_lines(i)).replace('** **', ' ') for i in items)

md = []
fn_defs = []
prev = None
para = None  # (kind, [texts], meta)
para_lvl = [None]
last_glyph = [None]
lastc = None
fnpage = None

def flush():
    global para
    if para:
        cur_table['n'] = None
        kind, texts = para
        t = join_lines(texts)
        if kind == 'p':
            md.append(t)
        elif kind == 'li':
            md.append('- ' + t)
        elif kind == 'li2':
            md.append('  - ' + t)
        elif kind.startswith('h'):
            md.append('#' * int(kind[1]) + ' ' + t)
        elif kind == 'fn':
            fn_defs.append(t)
        elif kind == 'toc':
            md.append(('- ' if para_lvl[0] in ('h1','h2','b','p') else '  - ') + t)
        elif kind == 'b' and re.match(r'\d+(\.\d+)*\.?\s', t):
            md.append(heading_for(t))
        elif kind == 'b':
            md.append('**' + t + '**')
        md.append('')
    para = None

def classify(l):
    ws = l['words']
    f, s = ws[0]['font']
    if is_bullet(ws[0]['t']) or (ws[0]['t'] == '-' and 'Calibri' in f):
        return 'li'
    body = [w for w in ws if w['font'][1] >= 10] or ws
    f, s = collections.Counter(w['font'] for w in body).most_common(1)[0][0]
    bold = 'Bold' in f
    if s >= 16: return 'h1'
    if s == 15: return 'h2'
    if s == 14: return 'h3'
    if s == 10 and re.fullmatch(r'\d+', ws[0]['t']) and ws[0]['font'][1] <= 10: return 'fn'
    if s == 10: return 'fncont'
    if bold and all('Bold' in w['font'][0] for w in body): return 'b'
    return 'p'


HEADER_WORDS = ('Liens sciences', 'Commentaires', 'Compétences développées', 'Connaissances', 'Notions et contenus', 'Capacités exigibles')
def is_header(r):
    return any(any(h == c.strip() for h in HEADER_WORDS) for c in r)
def only_first(r):
    return r[0] and not any(c for c in r[1:])
cur_table = {'n': None}
def emit_table(rows, n):
    # titre sur plusieurs lignes autour de la ligne d'en-tête (ex. « 1.1.3. ... » / en-tête / « des produits »)
    i = 0
    fixed = []
    while i < len(rows):
        r = rows[i]
        if (only_first(r) and i + 1 < len(rows) and is_header(rows[i + 1])
                and re.match(r'\d+\.\d+\.\d+\.', r[0]) and not re.match(r'\d', rows[i + 1][0])):
            h = list(rows[i + 1]); h[0] = (r[0] + ' ' + h[0]).strip()
            if i + 2 < len(rows) and only_first(rows[i + 2]) and not rows[i + 2][0].startswith('•'):
                h[0] = join_lines([h[0], rows[i + 2][0]]); i += 1
            fixed.append(h); i += 2; continue
        if (is_header(r) and r[0] and re.match(r'\d+\.\d+\.\d+\.', r[0]) and i + 1 < len(rows) and only_first(rows[i + 1])
                and not rows[i + 1][0].startswith('•') and not re.search(r'[.;:]$', rows[i + 1][0]) and len(rows[i + 1][0]) < 40):
            h = list(r); h[0] = join_lines([h[0], rows[i + 1][0]])
            fixed.append(h); i += 2; continue
        fixed.append(r); i += 1
    rows = fixed
    # continuation d'un tableau de la page précédente
    started = cur_table['n'] == n and md and md[-1] == '' and len(md) > 1 and md[-2].startswith('|') and not is_header(rows[0]) and not (only_first(rows[0]) and re.match(r'\d+\.\d+\.? ', rows[0][0]))
    if started:
        md.pop()
    if n == 1:
        for r in rows:
            parts = r[0].split('<br>')
            if r is rows[0] and len(parts) == 1 and len(parts[0]) < 40:
                md.append('**' + parts[0] + '**')
            else:
                for x in parts:
                    md.append(x.replace('\\|', '|')); md.append('')
            md.append('')
        cur_table['n'] = None
        return
    for r in rows:
        if only_first(r) and r[0].isupper() and len(r[0]) < 60:
            if md and md[-1] != '':
                md.append('')
            md.append('#### ' + r[0]); md.append('')
            started = False
            continue
        if only_first(r) and re.match(r'\d+(\.\d+)+\.? ', r[0]) and not r[0].startswith('•'):
            if md and md[-1] != '':
                md.append('')
            md.append(heading_for(r[0])); md.append('')
            started = False
            continue
        if not started:
            if md and md[-1] != '':
                md.append('')
            md.append('| ' + ' | '.join(r) + ' |')
            md.append('|' + '---|' * n)
            started = True
            continue
        md.append('| ' + ' | '.join(r) + ' |')
    md.append('')
    cur_table['n'] = n
def heading_for(t):
    m = re.match(r'(\d+(?:\.\d+)*)\.?\s', t)
    depth = m.group(1).count('.') + 1 if m else 1
    return '#' * min(3 + depth - 1, 6) + ' ' + t

prev_cols = {}
last_line = None
fnpara = None
toc = False
def flush_fn():
    global fnpara
    if fnpara:
        fn_defs.append(join_lines(fnpara))
    fnpara = None
def base_of(l):
    ws = [w for w in l['words'] if w['font'][1] >= 10] or l['words']
    return max(w['y1'] for w in ws)
def size_of(l):
    body = [w for w in l['words'] if w['font'][1] >= 10] or l['words']
    return collections.Counter(w['font'] for w in body).most_common(1)[0][0][1]
for kind, p in doc:
    if kind == 'placeholder':
        flush(); md.append('@@PAGES@@'); md.append(''); last_line = None; continue
    if kind == 'table':
        flush()
        rows = [[None if c is None else cell_text(c, len(r)) for c in r] for r in p['rows']]
        boxes = p['boxes']
        nb = max(len(r) for r in boxes)
        pc = prev_cols.get('centers')
        if pc and nb < len(pc) and md and md[-1] == '' and md[-2].startswith('|'):
            # tableau de suite avec moins de colonnes (cellules fusionnées sans trait) : on recale sur les colonnes précédentes
            nrows, nboxes = [], []
            for r, br in zip(rows, boxes):
                nr = [None] * len(pc); nbx = [None] * len(pc)
                for t, b in zip(r, br):
                    if b is None: continue
                    cov = [j for j, cx in enumerate(pc) if b[0] - 1 <= cx <= b[2] + 1]
                    if not cov: continue
                    nr[cov[0]] = t; nbx[cov[0]] = b
                    for j in cov[1:]:
                        nr[j] = None
                nrows.append(nr); nboxes.append(nbx)
            rows, boxes = nrows, nboxes
            p = dict(p, boxes=boxes)
            centers_override = dict(enumerate(pc))
        else:
            centers_override = None
        full = [r for r in boxes if all(r)]
        if full and len(full[0]) == nb:
            prev_cols['centers'] = [(b[0] + b[2]) / 2 for b in full[0]]
        if FILL:
            boxes = p['boxes']
            ncol = max(len(r) for r in boxes)
            centers = {}
            for r in boxes:
                for j, b in enumerate(r):
                    if b and j not in centers and (b[2] - b[0]) < 60:
                        centers[j] = (b[0] + b[2]) / 2
            if centers_override:
                centers = {j: c for j, c in centers_override.items() if j >= 2}
            for ri, r in enumerate(rows):
                for j in range(len(r)):
                    if r[j] is None and j in centers:
                        k = j - 1
                        while k >= 0 and boxes[ri][k] is None: k -= 1
                        if k >= 0 and boxes[ri][k][2] > centers[j] and re.fullmatch(r'\d(\[\^\d+\])?', r[k] or ''):
                            r[j] = r[k][0]
        rows = [r for r in rows if any(c for c in r if c)]
        if not rows:
            continue
        n = max(len(r) for r in rows)
        rows = [[(c or '') for c in r] + [''] * (n - len(r)) for r in rows]
        emit_table(rows, n)
        last_line = None
        continue
    l = p
    c = classify(l)
    t = words_text(l['words'])
    if c == 'li':
        rest = l['words'][1:]
        t = words_text(rest) if rest else ''
    if c == 'fn':
        flush_fn(); m = re.match(r'(\d+)\s*(.*)', t); fnpara = ['[^%s]: %s' % (m.group(1), m.group(2))]; fnpage = l['page']
        continue
    if c == 'fncont' and fnpara is not None and l['page'] == fnpage:
        fnpara.append(t); continue
    if c == 'fncont':
        c = 'p'
    same = last_line is not None and last_line['page'] == l['page']
    newpage = last_line is not None and not same
    pitch = (base_of(l) - base_of(last_line)) if same else 99
    close = same and pitch <= size_of(last_line) * 1.28
    if l['page'] == 1 and t == 'Sommaire':
        toc = True; flush(); md.append('## Sommaire'); md.append(''); last_line = l; continue
    if toc and l['page'] == 1:
        if para and para[0] == 'toc' and c == lastc and (close or re.match(r'[a-zà-ÿ]', t)):
            para[1].append(t)
        else:
            flush(); para = ('toc', [t]); para_lvl[0] = c
        lastc = c; last_line = l; continue
    toc = False
    if c == 'li':
        glyph = l['words'][0]['t']
        nested = glyph == '\uf02d' and last_glyph[0] in ('\uf0b7', 'nested') and para and para[0] in ('li', 'li2')
        flush(); para = ('li2' if nested else 'li', [t] if t else [])
        last_glyph[0] = 'nested' if nested else glyph
    elif para and para[0] == c and c.startswith('h') and close:
        para[1].append(t)
    elif para and para[0] in ('p', 'b') and c == para[0] and close:
        para[1].append(t)
    elif para and para[0] in ('p', 'b') and c == para[0] and newpage and not re.search(r'[.:;!?»)]$', para[1][-1]):
        para[1].append(t)
    elif para and para[0] in ('li', 'li2') and c in ('p', 'b') and close and l['x0'] > last_line['x0'] - 2:
        para[1].append(t)
    elif para and para[0] in ('li', 'li2') and c in ('p', 'b') and newpage and not re.search(r'[.;:]$', para[1][-1]):
        para[1].append(t)
    else:
        flush(); para = (c, [t])
    last_line = l
flush_fn()
flush()
text = '\n'.join(md).rstrip() + '\n'
if fn_defs:
    text += '\n' + '\n'.join(fn_defs) + '\n'
text = re.sub(r'\n{3,}', '\n\n', text)
open(out, 'w', encoding='utf-8').write(text)
# mots bruts pour la vérification
allw = []
for kind, p in doc:
    if kind == 'placeholder':
        continue
    if kind == 'line':
        allw += [w['t'] for w in p['words']]
    else:
        for r in p['rows']:
            for c in r:
                if c: allw += [w['t'] for w in c]
        allw += [w['t'] for w in p['orph']]
json.dump(allw, open(dump, 'w'), ensure_ascii=False)
