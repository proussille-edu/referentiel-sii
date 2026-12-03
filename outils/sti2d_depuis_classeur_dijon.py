import openpyxl, re, yaml, sys
wb=openpyxl.load_workbook(sys.argv[1])
clean=lambda s:' '.join(str(s).split())
# --- compétences
ws=wb['Compétences']; objs=[]; dim=None; obj=None
for r in range(2,ws.max_row+1):
    a,b,c,d,e,f,g,h=[ws.cell(r,i).value for i in range(1,9)]
    if a: dim=clean(a).replace('socio . culturelle','socio-culturelle')
    if b:
        m=re.match(r'(O\d)\s*[.\-–]*\s*(.*)',clean(b))
        obj={'code':m.group(1),'dimension':dim,'libelle':m.group(2).strip(),'competences':[]};objs.append(obj)
    if not c: continue
    code=clean(c).replace('C07','CO7')
    if not re.fullmatch(r'CO\d\.\d',code): continue
    inten={k:clean(v) for k,v in zip(['IT','I2D','2I2D'],[e,f,g]) if v not in (None,'')}
    conn=[x.strip() for x in str(h or '').split('/') if x.strip()]
    obj['competences'].append({'code':code,'cle':'STI2D-'+code,'libelle':clean(d),'intensite':inten,'connaissances':conn})
# --- connaissances
ws=wb['Connaissances']; doms=[]; A=B=C=None; n=0
def head(t):
    m=re.match(r'([\d.]+)\s*(.*)',clean(t)); return m.group(1).rstrip('.'),m.group(2)
for r in range(4,249):
    a,b,c,d=[ws.cell(r,i).value for i in (1,2,3,4)]
    if a and re.match(r'\d',str(a)):
        k,l=head(a); A={'code':k,'libelle':l,'chapitres':[]}; doms.append(A); B=C=None
    if b:
        k,l=head(b)
        if k=='4.1.1': k,l='4.1','Outils de représentation du réel'
        B={'code':k,'libelle':l,'sections':[]}; A['chapitres'].append(B); C=None
    if c:
        k,l=head(c)
        if k==B['code']: k=k  # titre répété
        C={'code':k,'libelle':l,'items':[]}; B['sections'].append(C)
    if d:
        tx=clean(d)
        if tx.startswith('33 semaines'): continue
        if C is None:
            C={'code':B['code'],'libelle':None,'items':[]}; B['sections'].append(C)
        niv={k:int(ws.cell(r,i).value) for i,k in ((5,'IT'),(6,'I2D')) if isinstance(ws.cell(r,i).value,(int,float))}
        C['items'].append({'cle':f"{C['code']}-{len(C['items'])+1}",'libelle':tx,'niveaux':niv})
# garder seulement ce qui concerne la 1re (IT ou I2D)
for A in doms:
    for B in A['chapitres']:
        for C in B['sections']:
            C['items']=[i for i in C['items'] if i['niveaux']]
        B['sections']=[C for C in B['sections'] if C['items']]
    A['chapitres']=[B for B in A['chapitres'] if B['sections']]
doms=[A for A in doms if A['chapitres']]
data={
 'source':{
  'texte':"Arrêté du 17 janvier 2019 (NOR MENE1901591A), BO spécial n° 1 du 22 janvier 2019, annexe 1",
  'url_arrete':'https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm',
  'url_annexe':'https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/61/0/spe591_annexe1_1063610.pdf',
  'verifie_le':None,
  'statut_libelles':"Libellés repris du classeur « Progression pédagogique STI2D » (académie de Dijon, octobre 2019), pas encore comparés mot pour mot à l'annexe du BO.",
 },
 'enseignements':[
  {'code':'IT','libelle':'Innovation technologique','classe':'1re'},
  {'code':'I2D','libelle':'Ingénierie et développement durable','classe':'1re'},
  {'code':'2I2D','libelle':'Ingénierie, innovation et développement durable','classe':'Terminale','hors_perimetre':True},
 ],
 'objectifs':objs,
 'connaissances':doms,
}
yaml.safe_dump(data,open(sys.argv[2],'w'),allow_unicode=True,sort_keys=False,width=4000)
ncomp=sum(len(o['competences']) for o in objs)
items=[i for A in doms for B in A['chapitres'] for C in B['sections'] for i in C['items']]
print(ncomp, sum('IT' in c['intensite'] for o in objs for c in o['competences']), sum('I2D' in c['intensite'] for o in objs for c in o['competences']), len(items), sum('IT' in i['niveaux'] for i in items), sum('I2D' in i['niveaux'] for i in items))
