# Vérifie en sens inverse que chaque cellule des tableaux du PDF du BO se retrouve dans les données.
# Usage : python3 outils/verifier_couverture_bo.py _data/lycee/si.yml annexe.pdf [page de départ, base 0]
# Dépendances : pdfplumber, pyyaml.
import pdfplumber,re,yaml,sys,unicodedata
def norm(s):
    s=unicodedata.normalize('NFC',s).replace(' ',' ')
    s=re.sub(r'-\s*\n\s*','-',s); return re.sub(r'\s+',' ',s).strip()
def strings(o):
    if isinstance(o,dict):
        for v in o.values(): yield from strings(v)
    elif isinstance(o,list):
        for v in o: yield from strings(v)
    elif isinstance(o,str): yield o
data=yaml.safe_load(open(sys.argv[1]));D=' ⏐ '.join(norm(s) for s in strings(data))
D2=D.replace('↔','').replace('→','')
HDR={'Liens sciences','IT','I2D','AC','ITEC','EE','SIN','Commentaires','2I2D','Connaissances','Compétences développées','Objectifs de formation','Connaissances associées','Classe',''}
miss=0;tot=0
with pdfplumber.open(sys.argv[2]) as P:
    for pn,pg in enumerate(P.pages[int(sys.argv[3]) if len(sys.argv)>3 else 0:]):
        for t in pg.extract_tables():
            for r in t:
                for c in r:
                    if not c: continue
                    for piece in re.split(r'|\n(?=- )|\n(?=[A-ZÉ][a-zé]+ [a-zé])',c):
                        n=norm(piece).lstrip('- ').strip()
                        if n in HDR or re.fullmatch(r'[\dX\-/ .]+|(AC|EE|ITEC|SIN)\d|1e|Tale|T ale|1 e',n) or len(n)<4: continue
                        tot+=1
                        # retire l'éventuel numéro de rubrique
                        n2=re.sub(r'^\d+(\.\d+)*\.\s*','',n)
                        if n2 in D or n2 in D2: continue
                        # tolère les cellules regroupant plusieurs libellés : chaque phrase
                        sents=[x for x in re.split(r'(?<=[.;:])\s+',n2) if len(x)>3]
                        if sents and all(x in D or x in D2 for x in sents): continue
                        lines=[norm(x).lstrip('- ') for x in c.split('\n') if len(x.strip())>3]
                        # recolle les lignes de continuation (minuscule initiale)
                        L=[]
                        for x in lines:
                            if L and (x[:1].islower() or L[-1].endswith((',','de','des','et','du','d’','à','la','le','les'))): L[-1]+=' '+x
                            else: L.append(x)
                        if all(x in D or x in D2 for x in L): continue
                        miss+=1; print('p%d'%(pn+1+(int(sys.argv[3]) if len(sys.argv)>3 else 0)),'|',n[:200])
print('cellules',tot,'non retrouvées',miss)
