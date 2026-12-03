# Vérifie que chaque chaîne de _data/lycee/*.yml se retrouve telle quelle dans le PDF officiel du BO.
# Usage : python3 outils/verifier_libelles_bo.py _data/lycee/sti2d.yml annexe.pdf
# Dépendances : pdftotext (poppler), pdfplumber, pyyaml.
import pdfplumber,subprocess,re,yaml,sys,unicodedata
def corpus(pdf):
    parts=[]
    for mode in ('-raw','-layout',''):
        args=['pdftotext']+([mode] if mode else [])+[pdf,'-']
        parts.append(subprocess.run(args,capture_output=True,text=True).stdout)
    with pdfplumber.open(pdf) as P:
        for pg in P.pages:
            for t in pg.extract_tables():
                for r in t:
                    for c in r:
                        if c: parts.append(c)
            parts.append(pg.extract_text() or '')
    return parts
def norm(s):
    s=unicodedata.normalize('NFC',s).replace('',' ').replace(' ',' ').replace(' ',' ')
    s=re.sub(r'-\s*\n\s*','-',s)         # coupure de ligne après tiret
    s=re.sub(r'\s+',' ',s)
    return s.strip()
def loose(s):  # pour classer les écarts
    s=norm(s).replace('’',"'").replace('–','-').replace('œ','oe').lower()
    s=re.sub(r'\s*-\s*','-',s); s=re.sub(r'[«»"]','',s)
    return re.sub(r'\s+',' ',s)
SKIP={'cle','code','ligne','classe','classes','url_arrete','url_annexe','verifie_le','alias','specialite','specialite_de','ordre_niveaux','niveau','tableau','page','connaissances_ref'}
def strings(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in SKIP: continue
            yield from strings(v,path+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from strings(v,path+f'[{i}]')
    elif isinstance(o,str):
        yield path,o
data=yaml.safe_load(open(sys.argv[1])); pdf=sys.argv[2]
C=[norm(p) for p in corpus(pdf)]; big=' ⏐ '.join(C); bigl=loose(big)
# version sans coupures de cellules: aussi concat des mots
ok=0;fail=[]
for p,s in strings(data):
    if re.fullmatch(r'[\dX\-/ .]+',s): continue
    n=norm(s)
    if n in big: ok+=1; continue
    fail.append((p,s,'casse/ponctuation' if loose(s) in bigl else 'ABSENT'))
print('ok',ok,'écarts',len(fail))
for p,s,k in fail: print(k,'|',p,'|',s[:160])
