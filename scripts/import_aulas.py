import sqlite3, re, glob
con=sqlite3.connect('/workspace/biblia/biblia_estudo.sqlite'); cur=con.cursor()
B='/workspace/biblia'
cur.execute("INSERT OR IGNORE INTO cursos(id,nome,plataforma,professor) VALUES(1,'A Bíblia Comentada com Rodrigo Silva','https://app.abibliafalaoficial.com.br/platform','Rodrigo Silva')")
A='/home/box/agent-data/agents/c993eadc-1606-447f-af84-6f8c7a1ae9cf/attachments/'
aulas=[
 (1,'f3765d9ee40ea78ea6138507f70451022eded064ecea7c2a926343ef7d3f83cc.vtt','Introdução ao Gênesis: autoria mosaica e gênero literário','Autoria e data do Gênesis; escrita alfabética do Sinai; esboço em sete partes; Gênesis 1 como poesia com prosa / narrativa histórica; vav conjuntivo; verbos finitos; toledot; Novo Testamento e Jesus sobre Moisés.'),
 (2,'f8ddc50c3a60d966aba09863b8892733558ae7154237bb06b096064aaf2b48a2.vtt','O sentido de "No princípio criou Deus os céus e a terra"','Diferenças entre Gênesis e os mitos de criação; Bereshit e o nome do livro; pontuação massorética; be-/ba- e o artigo; Midrash Rabá e a Torá como arquiteto; sentidos de reshit; Colossenses 1 e João 1: Cristo como o reshit.'),
 (3,'c0c9ea3b4a0c3895cec4436d1fa44e61f54c366e3e5b2a251d65301c1b019a1a.vtt','A idade da Terra e a teoria da brecha (intervalo/hiato)','Gênesis 1:1-2; teoria da brecha de Thomas Chalmers; yom com ordinal; vav disjuntivo; hayetah; tohu vavohu; Dt 32:10; Jr 4:23; Is 45:18; argumentos bíblicos contra a brecha.'),
 (4,'5fbe6676cf3a6ef20eba4f5671cbf9617c9be72d1a2403cfd4ab195bdf27409b.vtt','Autoria do Gênesis e a hipótese documentária','Alta crítica; hipótese documentária (Astruc, Wellhausen; JEDP); Elohim x YHWH Elohim; supostas contradições entre Gn 1 e 2 e no dilúvio; respostas: estilo e nomes divinos, Kitchen, inscrição de Uni, recapitulação e paralelismo em pares.'),
 (5,'b38a46a201858d1e4020b29644d397577b0369462a24f38d0e8a5ebf3189d2ad.vtt','Seria o Gênesis um plágio?','Arqueologia da Mesopotâmia; Dilmun, Edin; Enuma Elish; selos sumérios; Adapa; Lista Real Suméria; mitos egípcios (Khnum); Atrahasis; semelhanças e diferenças; Babel und Bibel (Delitzsch); tese da memória histórica comum.'),
]
def secs(t):
    h,m,s=t.split(':'); return int(h)*3600+int(m)*60+float(s)
for num,fn,tit,tema in aulas:
    raw=open(A+fn,encoding='utf-8').read()
    blocks=re.split(r'\n\s*\n',raw)
    cues=[]
    for b in blocks:
        lines=b.strip().split('\n')
        for i,l in enumerate(lines):
            m=re.match(r'(\d\d:\d\d:\d\d\.\d+) --> (\d\d:\d\d:\d\d\.\d+)',l)
            if m:
                t=' '.join(x.strip() for x in lines[i+1:]).strip()
                t=re.sub(r'<[^>]+>','',t)
                if t: cues.append((m.group(1),m.group(2),t))
                break
    dur=cues[-1][1]
    cur.execute("INSERT OR REPLACE INTO aulas(id,curso_id,numero,titulo,tema,livro_foco_id,arquivo_legenda_original,arquivo_transcricao,duracao,duracao_segundos) VALUES(?,1,?,?,?,1,?,?,?,?)",
        (num,num,tit,tema,fn,f'{B}/transcricoes/aula-0{num}.vtt',dur[:8],secs(dur)))
    for i,(s,e,t) in enumerate(cues,1):
        cur.execute("INSERT INTO segmentos(aula_id,ordem,inicio,fim,inicio_seg,texto) VALUES(?,?,?,?,?,?)",(num,i,s,e,secs(s),t))
    full=' '.join(t for _,_,t in cues)
    cur.execute("INSERT OR REPLACE INTO transcricoes(aula_id,texto_integral,vtt_original) VALUES(?,?,?)",(num,full,raw))
con.commit()
print(cur.execute("select numero,titulo,duracao,(select count(*) from segmentos s where s.aula_id=a.id) from aulas a").fetchall())
