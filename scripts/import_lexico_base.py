import sqlite3, json, re
con=sqlite3.connect('/workspace/biblia/biblia_estudo.sqlite'); cur=con.cursor()
def loadjs(fn):
    s=open(fn,encoding='utf-8').read()
    i=s.index('{'); j=s.rindex('}')
    return json.loads(s[i:j+1])
H=loadjs('/workspace/biblia/fontes/strongs-hebrew.js'); G=loadjs('/workspace/biblia/fontes/strongs-greek.js')
step={}
for fn in ['tbesh.txt','tbesg.txt']:
    for line in open('/workspace/biblia/fontes/'+fn,encoding='utf-8'):
        p=line.rstrip('\n').split('\t')
        if len(p)>7 and re.match(r'^[HG]\d',p[0]):
            b=re.match(r'^([HG])0*(\d+)',p[0]); b=b.group(1)+b.group(2)
            if b not in step or '=' in p[1] and p[1].split('=')[0].strip()==p[0]:
                step.setdefault(b,(p[5],re.sub(r'<[^>]+>',' ',p[7]).strip()))
# aramaico: strongs usados com morfologia aramaica
aram=set(r[0] for r in cur.execute("select distinct strong_principal from palavras_ocorrencias where lingua='aramaico'"))
heb=set(r[0] for r in cur.execute("select distinct strong_principal from palavras_ocorrencias where lingua='hebraico'"))
n=0
for d,lang in ((H,'hebraico'),(G,'grego')):
    for k,v in d.items():
        b=re.match(r'^([HG])0*(\d+)',k); b=b.group(1)+b.group(2)
        lg=lang
        if lang=='hebraico' and b in aram and b not in heb: lg='aramaico'
        st=step.get(b)
        cur.execute('INSERT OR IGNORE INTO lexico(strong,lingua,lema,escrita_original,transliteracao_strong,pronuncia,raiz,classe_gramatical,definicao_strong,definicao_step,status_verificacao) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
          (b,lg,v.get('xlit') or v.get('translit') or v.get('lemma'),v.get('lemma'),v.get('xlit') or v.get('translit'),v.get('pron'),v.get('derivation'),st[0] if st else None,
           (v.get('strongs_def','') or '').strip()+' | KJV: '+(v.get('kjv_def','') or ''), st[1] if st else None,'verificado (Strong/STEPBible)'))
        n+=1
con.commit()
print(n, cur.execute('select count(*) from lexico').fetchone(), cur.execute("select lingua,count(*) from lexico group by 1").fetchall())
print(cur.execute("select strong,lema,escrita_original,transliteracao_strong,classe_gramatical from lexico where strong in ('H7225','G3056','H8414','H922','H8415')").fetchall())
