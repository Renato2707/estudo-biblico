import sqlite3, json, re, unicodedata, collections
con=sqlite3.connect('/workspace/biblia/biblia_estudo.sqlite'); cur=con.cursor()
def norm(s):
    s=unicodedata.normalize('NFD',s or '')
    s=''.join(c for c in s if unicodedata.category(c)[0]=='L')
    return s.lower().replace('ς','σ').replace('ϲ','σ')
def base(s):
    m=re.match(r'^G0*(\d+)',s or ''); return 'G'+m.group(1) if m else None
# mapa lema -> strong a partir das palavras já alinhadas
m=collections.defaultdict(collections.Counter)
for lem,st in cur.execute("select lemma,strong_principal from palavras_ocorrencias where lingua='grego' and strong_principal is not null"):
    m[norm(lem)][st]+=1
# TBESG
tb=collections.defaultdict(set)
for line in open('/workspace/biblia/fontes/tbesg.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    if len(p)>4 and re.match(r'^G\d',p[0]):
        for part in re.split(r'[,;] ?',p[3]):
            tb[norm(part)].add(base(p[0]))
filled=0; left=[]
for pid,lem in cur.execute("select id,lemma from palavras_ocorrencias where lingua='grego' and strong_principal is null").fetchall():
    n=norm(lem); st=None; src=None
    if n in m and len(m[n])==1: st=m[n].most_common(1)[0][0]; src='lema'
    elif n in m:
        c=m[n]; top=c.most_common()
        if top[0][1] >= 3*sum(v for k,v in top[1:]): st=top[0][0]; src='lema-maioria'
    if not st and n in tb and len(tb[n])==1: st=list(tb[n])[0]; src='TBESG'
    if st:
        cur.execute("update palavras_ocorrencias set strong_principal=?, strong_componentes=?, fonte=fonte||' + Strong por '||? where id=?",(st,st,src,pid)); filled+=1
    else: left.append(lem)
con.commit()
print('filled',filled,'left',len(left),collections.Counter(left).most_common(40))
