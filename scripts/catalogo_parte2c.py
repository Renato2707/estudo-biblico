#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sqlite3
con = sqlite3.connect('/workspace/biblia/biblia_estudo.sqlite'); cur = con.cursor()
cur.execute('PRAGMA foreign_keys=ON')
def vid(ref):
    r = cur.execute('select id from versiculos where ref=?', (ref,)).fetchone()
    if not r: raise SystemExit('REF INEXISTENTE: '+ref)
    return r[0]
def getid(tab, col, val):
    r = cur.execute(f'select id from {tab} where {col}=?', (val,)).fetchone()
    if not r: raise SystemExit(f'{tab} inexistente: {val}')
    return r[0]
def lid(key):
    if key[0] in 'HG' and key[1:].isdigit(): return getid('lexico','strong',key)
    return getid('lexico','lema',key)
tid = lambda n: getid('teorias','nome',n)
parid = lambda n: getid('paralelos_extrabiblicos','nome',n)
pid = lambda n: getid('pessoas','nome',n)
evid = lambda n: getid('eventos','nome',n)
eid = lambda n: getid('eruditos','nome',n)
oid = lambda t: getid('obras','titulo',t)
plid = lambda n: getid('lugares','nome',n)
pvid = lambda n: getid('povos','nome',n)

# ---------- aula_entidades ----------
AE = [
 (1,'pessoas','Moisés','00:01:32','Autoria do Gênesis'),(1,'pessoas','Estêvão','00:05:03','Discurso em Atos 7'),
 (1,'pessoas','Adão','00:20:15','toledot de Adão até Abraão'),(1,'pessoas','Abraão','00:20:25',None),(1,'pessoas','Isaque','00:09:59',None),
 (1,'pessoas','Jacó (Israel)','00:20:25',None),(1,'pessoas','José','00:09:59',None),(1,'pessoas','Noé','00:09:59',None),(1,'pessoas','Jesus Cristo','00:21:15','Jesus tratou o Gênesis como história escrita por Moisés'),
 (1,'lugares','Península do Sinai','00:04:08',None),(1,'lugares','Monte Sinai (Horebe)','00:04:13',None),(1,'lugares','Midiã','00:04:29',None),
 (1,'lugares','Serabit el-Khadim','00:07:31',None),(1,'lugares','Negueve','00:04:44',None),(1,'lugares','Mar Morto (Qumran)','00:01:22',None),(1,'lugares','Egito','00:05:20',None),(1,'lugares','Suméria','00:03:14',None),
 (1,'povos','egípcios','00:05:20',None),(1,'povos','fenícios','00:03:52',None),(1,'povos','mineiros do Sinai','00:07:27',None),(1,'povos','gregos','00:09:30',None),(1,'povos','sumérios','00:03:14',None),
 (1,'eruditos','Henry Rawlinson','00:09:32',None),(1,'eruditos','Jean-François Champollion','00:09:32',None),(1,'eruditos','Walter C. Kaiser Jr.','00:14:28',None),
 (1,'eruditos','Gordon J. Wenham','00:15:15',None),(1,'eruditos','Wilhelm Gesenius','00:16:11',None),(1,'eruditos','Umberto Cassuto','00:15:15',None),
 (1,'obras',"Gesenius' Hebrew Grammar",'00:16:11',None),(1,'obras','Word Biblical Commentary – Genesis','00:15:15',None),(1,'obras','Hino Nacional Brasileiro','00:12:04',None),
 (1,'eventos','Manuscritos do Mar Morto','00:01:03',None),(1,'eventos','Escrita do Gênesis por Moisés','00:04:08',None),(1,'eventos','Surgimento da escrita proto-alfabética no Sinai','00:07:00',None),
 (1,'eventos','Travessia do Mar Vermelho','00:18:49',None),(1,'eventos','Decifração do cuneiforme e dos hieróglifos','00:09:30',None),
 (1,'teorias','Autoria mosaica do Gênesis','00:02:36',None),(1,'teorias','Crítica da autoria mosaica (compilação na monarquia)','00:02:03',None),(1,'teorias','Gênesis 1 como poesia sem valor histórico','00:10:42',None),
 (2,'pessoas','Jesus Cristo','00:21:18','Cristo como o reshit'),(2,'pessoas','Paulo','00:16:36',None),(2,'pessoas','João (evangelista)','00:19:46',None),(2,'pessoas','Ptolomeu','00:05:25',None),
 (2,'lugares','Alexandria','00:05:25',None),
 (2,'povos','egípcios','00:00:59',None),(2,'povos','sumérios','00:00:59',None),(2,'povos','gregos','00:00:59',None),(2,'povos','babilônios','00:00:59',None),(2,'povos','hindus','00:00:59',None),
 (2,'obras','Midrash Rabá (Bereshit Rabá)','00:12:16',None),(2,'obras','Septuaginta (tradução grega)','00:05:25',None),(2,'obras','Dicionário Aurélio','00:14:10',None),
 (2,'eventos','Tradução grega (Septuaginta)','00:05:25',None),(2,'eventos','Criação','00:00:30',None),
 (2,'teorias','Leitura cristológica de Bereshit (reshit = Cristo)','00:10:59',None),
 (2,'paralelos_extrabiblicos','Epopeia de Gilgamesh','00:03:21',None),(2,'paralelos_extrabiblicos','Mitos egípcios da criação','00:03:29',None),(2,'paralelos_extrabiblicos','Zep tepi (tempos primordiais egípcios)','00:04:23',None),
 (2,'paralelos_extrabiblicos','Mitos gregos, cananeus, sumérios e egípcios (deuses filhos do universo)','00:02:14',None),
 (3,'pessoas','Raquel','00:13:31',None),(3,'pessoas','Adão','00:13:31',None),(3,'pessoas','Satanás (Lúcifer)','00:02:43',None),(3,'pessoas','Paulo','00:21:04',None),(3,'pessoas','Pedro','00:22:58',None),(3,'pessoas','Lucy (Australopithecus)','00:04:07',None),
 (3,'eruditos','Thomas Chalmers','00:01:49',None),(3,'eruditos','Charles Darwin','00:05:42',None),(3,'eruditos','C. I. Scofield','00:04:48',None),(3,'eruditos','Keil e Delitzsch','00:14:47',None),
 (3,'obras','Bíblia de Referência Scofield','00:04:48',None),(3,'obras','Comentário Keil-Delitzsch do Antigo Testamento','00:14:47',None),
 (3,'teorias','Teoria da brecha (intervalo, hiato)','00:01:45',None),(3,'teorias','Dia-era (dias da criação como longas eras)','00:07:50',None),
 (3,'eventos','Surgimento da teoria da brecha','00:01:08',None),(3,'eventos','Dilúvio "de Lúcifer" (teoria da brecha)','00:03:08',None),(3,'eventos','Rebelião de Lúcifer','00:02:43',None),(3,'eventos','Estado inicial da terra (tohu vavohu)','00:12:01',None),
 (4,'pessoas','Moisés','00:01:03',None),(4,'pessoas','Jesus Cristo','00:01:29',None),(4,'pessoas','Eva','00:08:31',None),(4,'pessoas','Uni','00:12:29',None),(4,'pessoas','Donald Trump','00:15:47',None),(4,'pessoas','Davi','00:21:51',None),
 (4,'eruditos','Jean Astruc','00:03:19',None),(4,'eruditos','Julius Wellhausen','00:03:20',None),(4,'eruditos','Norman L. Whybray','00:10:22',None),(4,'eruditos','Kenneth A. Kitchen','00:12:01',None),(4,'eruditos','Gleason L. Archer','00:20:21',None),
 (4,'obras','Introduction to the Pentateuch','00:10:22',None),
 (4,'teorias','Hipótese documentária (JEDP)','00:03:12',None),(4,'teorias','Autoria mosaica do Gênesis','00:01:03',None),
 (4,'eventos','Inscrição de Uni','00:12:29',None),(4,'eventos','Dilúvio','00:09:10',None),
 (4,'paralelos_extrabiblicos','Inscrição biográfica de Uni','00:12:29',None),(4,'paralelos_extrabiblicos','Relatos de criação egípcios em pares','00:20:58',None),(4,'paralelos_extrabiblicos','Enki e Ninmah','00:24:06',None),
 (4,'lugares','Egito','00:20:29',None),
 (5,'lugares','Mesopotâmia','00:02:33',None),(5,'lugares','Rio Tigre','00:02:39',None),(5,'lugares','Rio Eufrates','00:02:39',None),(5,'lugares','Dilmun','00:05:09',None),(5,'lugares','Eridu','00:12:36',None),
 (5,'lugares','Uruk','00:12:14',None),(5,'lugares','Biblioteca de Assurbanipal','00:12:02',None),(5,'lugares','Museu Britânico','00:10:52',None),(5,'lugares','Jardim do Éden','00:05:53',None),(5,'lugares','Iraque','00:02:39',None),
 (5,'povos','sumérios','00:03:16',None),(5,'povos','babilônios','00:04:33',None),(5,'povos','assírios','00:04:33',None),(5,'povos','persas','00:04:33',None),
 (5,'pessoas','Adão','00:11:09',None),(5,'pessoas','Moisés','00:25:55',None),(5,'pessoas','Saddam Hussein','00:02:57',None),
 (5,'eruditos','Friedrich Delitzsch','00:22:07',None),(5,'eruditos','William W. Hallo','00:23:12',None),(5,'eruditos','Gordon J. Wenham','00:23:24',None),
 (5,'obras','Babel und Bibel','00:22:15',None),(5,'obras','The Context of Scripture','00:23:12',None),
 (5,'teorias','Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','00:15:08',None),(5,'teorias','Gênesis como criação lendária','00:00:54',None),(5,'teorias','Memória histórica comum (Gênesis e mitos remetem ao mesmo evento)','00:24:43',None),
 (5,'eventos','Babel und Bibel','00:22:07',None),(5,'eventos','Dilúvio','00:04:33',None),(5,'eventos','Jardim do Éden','00:05:53',None),
 (5,'paralelos_extrabiblicos','Enuma Elish','00:06:47',None),(5,'paralelos_extrabiblicos','Dilmun e Edin (paraíso sumério)','00:05:09',None),(5,'paralelos_extrabiblicos','Selo sumério do casal, da árvore e da serpente','00:10:23',None),
 (5,'paralelos_extrabiblicos','Mito de Adapa','00:11:09',None),(5,'paralelos_extrabiblicos','Vaso de Uruk','00:12:14',None),(5,'paralelos_extrabiblicos','Lista Real Suméria','00:12:36',None),
 (5,'paralelos_extrabiblicos','Khnum e a criação do homem','00:13:34',None),(5,'paralelos_extrabiblicos','Atrahasis','00:15:45',None),(5,'paralelos_extrabiblicos','Anunnaki criando o primeiro ser humano','00:14:43',None),(5,'paralelos_extrabiblicos','Prometeu e Atena','00:14:47',None),
]
for a,tipo,nome,t,ctx in AE:
    tab = tipo; col = 'titulo' if tipo=='obras' else 'nome'
    i = getid(tab,col,nome)
    cur.execute('INSERT OR IGNORE INTO aula_entidades(aula_id,entidade_tipo,entidade_id,tempo,contexto) VALUES(?,?,?,?,?)',(a,tipo,i,t,ctx))

# ---------- tags ----------
TAGS = {
 'autoria mosaica': ['teorias:Autoria mosaica do Gênesis','teorias:Crítica da autoria mosaica (compilação na monarquia)','pessoas:Moisés','aulas:1','aulas:4','versiculos:At 7:22'],
 'hipótese documentária': ['teorias:Hipótese documentária (JEDP)','aulas:4','eruditos:Julius Wellhausen','eruditos:Jean Astruc'],
 'alta crítica': ['teorias:Hipótese documentária (JEDP)','teorias:Crítica da autoria mosaica (compilação na monarquia)','aulas:4'],
 'teoria da brecha': ['teorias:Teoria da brecha (intervalo, hiato)','aulas:3','eruditos:Thomas Chalmers','versiculos:Gn 1:1','versiculos:Gn 1:2'],
 'idade da terra': ['aulas:3','teorias:Teoria da brecha (intervalo, hiato)'],
 'plágio': ['teorias:Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','aulas:5'],
 'memória histórica comum': ['teorias:Memória histórica comum (Gênesis e mitos remetem ao mesmo evento)','aulas:5'],
 'criação': ['eventos:Criação','versiculos:Gn 1:1','versiculos:Gn 1:2','versiculos:Gn 2:4','lexico:H1254','lexico:H7225'],
 'cristologia': ['teorias:Leitura cristológica de Bereshit (reshit = Cristo)','lexico:H7225','lexico:G3056','versiculos:Jo 1:1','versiculos:Cl 1:15','pessoas:Jesus Cristo','aulas:2'],
 'gênero literário': ['teorias:Gênesis 1 como poesia sem valor histórico','aulas:1','lexico:H9002'],
 'poesia e prosa': ['teorias:Gênesis 1 como poesia sem valor histórico','aulas:1','aulas:2'],
 'narrativa histórica': ['aulas:1','lexico:H8435','lexico:H9002','versiculos:Êx 14:21'],
 'toledot': ['lexico:H8435','lexico:H428','versiculos:Gn 2:4','versiculos:Gn 5:1','aulas:1'],
 'vav': ['lexico:H9002','aulas:1','aulas:3'],
 'nomes divinos': ['lexico:H430','lexico:H3068','aulas:4','teorias:Hipótese documentária (JEDP)'],
 'paralelismo': ['aulas:4','versiculos:Sl 51:3','paralelos_extrabiblicos:Enki e Ninmah'],
 'recapitulação': ['aulas:4','eruditos:Gleason L. Archer','versiculos:Gn 2:4'],
 'escrita e alfabeto': ['aulas:1','eventos:Surgimento da escrita proto-alfabética no Sinai','lugares:Serabit el-Khadim'],
 'arqueologia': ['aulas:1','aulas:5','eventos:Manuscritos do Mar Morto'],
 'mitos de criação': ['aulas:2','aulas:5'],
 'dilúvio': ['eventos:Dilúvio','aulas:4','aulas:5','paralelos_extrabiblicos:Lista Real Suméria'],
 'Éden': ['eventos:Jardim do Éden','lexico:H5731','lugares:Jardim do Éden','paralelos_extrabiblicos:Dilmun e Edin (paraíso sumério)','versiculos:Gn 2:8'],
 'tohu vavohu': ['lexico:H8414','lexico:H922','versiculos:Gn 1:2','versiculos:Dt 32:10','versiculos:Jr 4:23','versiculos:Is 45:18'],
 'sábado': ['lexico:H7676','versiculos:Gn 2:2','versiculos:Êx 20:11'],
 'morte e pecado': ['eventos:Queda (pecado de Adão)','versiculos:Rm 5:12'],
 'genealogia': ['lexico:H8435','lexico:G1078'],
 'nome do livro': ['lexico:G1078','lexico:H7225','aulas:2'],
}
for nome,links in TAGS.items():
    cur.execute('INSERT INTO tags(nome) VALUES(?)',(nome,))
    tg = cur.lastrowid
    for l in links:
        tipo,val = l.split(':',1)
        if tipo=='versiculos': i=vid(val)
        elif tipo=='lexico': i=lid(val)
        elif tipo=='aulas': i=int(val)
        else: i=getid(tipo,'titulo' if tipo=='obras' else 'nome',val)
        cur.execute('INSERT OR IGNORE INTO tag_links(tag_id,entidade_tipo,entidade_id) VALUES(?,?,?)',(tg,tipo,i))

# ---------- relações ----------
R = [
 ('versiculos','Gn 1:1','paralelo_de','versiculos','Jo 1:1','João abre com "No princípio" e identifica o princípio com o Verbo.','aula 2, 00:19:46',2,'00:19:46'),
 ('versiculos','Gn 1:1','paralelo_de','versiculos','Cl 1:15','Paulo aplica a Cristo os sentidos de reshit.','aula 2, 00:17:11',2,'00:17:11'),
 ('versiculos','Gn 1:1','interpretado_por','obras','Midrash Rabá (Bereshit Rabá)','A Torá como arquiteto da criação.','aula 2, 00:12:16',2,'00:12:16'),
 ('versiculos','Pv 8:22','citado_em','obras','Midrash Rabá (Bereshit Rabá)','Citado pelo Midrash sobre Gn 1:1.','aula 2, 00:12:14',2,'00:12:14'),
 ('lexico','H7225','relacionado_a','lexico','H7218','Strong: reshit deriva "from the same as H7218 (רֹאשׁ)".','Strong',None,None),
 ('lexico','H7225','comparado_a','lexico','zep tepi','Ambos ligados a "primeiro/princípio"; zep tepi escrito com cabeça humana.','aula 2, 00:04:23',2,'00:04:23'),
 ('lexico','H8415','comparado_a','lexico','Tiamat','Semelhança fonética sugerida por alguns e negada por muitos.','aula 5, 00:09:31',5,'00:09:31'),
 ('lexico','H5731','comparado_a','lexico','edin / edenu','Semelhança apontada na aula 5.','aula 5, 00:05:20',5,'00:05:20'),
 ('lexico','G1078','nome_grego_de','livros','1','Gênesis é o nome grego do livro Bereshit.','aula 2, 00:05:33',2,'00:05:33'),
 ('versiculos','Gn 1:2','mesmo_vocabulario','versiculos','Dt 32:10','tohu em paralelo com midbar.','aula 3, 00:15:28',3,'00:15:28'),
 ('versiculos','Gn 1:2','mesmo_vocabulario','versiculos','Jr 4:23','tohu vavohu em contexto de juízo.','aula 3, 00:16:13',3,'00:16:13'),
 ('versiculos','Gn 1:2','mesmo_vocabulario','versiculos','Is 45:18','Deus não criou a terra para ser tohu.','aula 3, 00:17:15',3,'00:17:15'),
 ('versiculos','Gn 2:7','contraste_gramatical','versiculos','Gn 29:17','hayah como mudança de estado x continuidade de estado.','aula 3, 00:13:31',3,'00:13:31'),
 ('versiculos','Êx 14:21','mesmo_evento_em_outro_genero','versiculos','Êx 15:1','Narrativa (Êx 14) e poesia (Êx 15) do mesmo evento; distribuição de verbos diferente.','aula 1, 00:18:49',1,'00:18:49'),
 ('versiculos','Gn 1:1','recapitulacao','versiculos','Gn 2:4','Gn 2 recapitula a criação de Gn 1 (técnica de recapitulação).','aula 4, 00:20:21',4,'00:20:21'),
 ('versiculos','Gn 1:11','aparente_contradicao_alegada','versiculos','Gn 2:5','Vegetação geral x vegetação cultivada do jardim.','aula 4, 00:16:50',4,'00:16:50'),
 ('versiculos','Gn 1:25','aparente_contradicao_alegada','versiculos','Gn 2:19','Ordem animais/homem; "havendo formado".','aula 4, 00:19:01',4,'00:19:01'),
 ('versiculos','Gn 6:19','aparente_contradicao_alegada','versiculos','Gn 7:2','Dois de cada espécie x sete pares dos limpos.','aula 4, 00:09:39',4,'00:09:39'),
 ('versiculos','Gn 1:27','aparente_contradicao_alegada','versiculos','Gn 2:22','Criação simultânea x sucessiva de homem e mulher, segundo os críticos.','aula 4, 00:08:31',4,'00:08:31'),
 ('pessoas','Moisés','autor_tradicional_de','livros','1','Tradição judaico-cristã.','aulas 1 e 4',1,'00:01:32'),
 ('pessoas','Moisés','autor_tradicional_de','livros','18','"provavelmente o livro de Jó" (aula 1).','aula 1, 00:04:44',1,'00:04:44'),
 ('teorias','Teoria da brecha (intervalo, hiato)','proposta_por','eruditos','Thomas Chalmers',None,'aula 3, 00:01:49',3,'00:01:49'),
 ('teorias','Hipótese documentária (JEDP)','proposta_por','eruditos','Jean Astruc',None,'aula 4, 00:03:19',4,'00:03:19'),
 ('teorias','Hipótese documentária (JEDP)','sistematizada_por','eruditos','Julius Wellhausen',None,'aula 4, 00:03:20',4,'00:03:20'),
 ('teorias','Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','proposta_por','eruditos','Friedrich Delitzsch',None,'aula 5, 00:22:07',5,'00:22:07'),
 ('teorias','Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','contraposta_por','teorias','Memória histórica comum (Gênesis e mitos remetem ao mesmo evento)',None,'aula 5, 00:24:43',5,'00:24:43'),
 ('paralelos_extrabiblicos','Enuma Elish','comparado_com','versiculos','Gn 1:1',None,'aula 5, 00:08:53',5,'00:08:53'),
 ('paralelos_extrabiblicos','Mito de Adapa','comparado_com','pessoas','Adão',None,'aula 5, 00:11:09',5,'00:11:09'),
 ('eventos','Dilúvio','memoria_comum_com','paralelos_extrabiblicos','Lista Real Suméria','Os sumérios se diziam descendentes dos sobreviventes do dilúvio.','aula 5, 00:04:33',5,'00:04:33'),
 ('eventos','Dilúvio','memoria_comum_com','paralelos_extrabiblicos','Atrahasis',None,'aula 5, 00:15:45',5,'00:15:45'),
 ('eventos','Criação','memoria_comum_com','paralelos_extrabiblicos','Enuma Elish',None,'aula 5, 00:24:43',5,'00:24:43'),
 ('aulas','1','continua_em','aulas','2','A aula 1 anuncia o estudo de "No princípio criou Deus os céus e a terra".','aula 1, 00:21:43',1,'00:21:43'),
 ('aulas','4','retoma','aulas','1','A aula 4 volta ao tema da autoria tratado na aula 1.','aula 4, 00:00:00',4,'00:00:00'),
 ('aulas','5','continua_de','aulas','4','A aula 5 retoma a hipótese documentária da aula anterior.','aula 5, 00:01:12',5,'00:01:12'),
]
def rid(tipo,val):
    if tipo=='versiculos': return vid(val)
    if tipo=='lexico': return lid(val)
    if tipo in ('aulas','livros'): return int(val)
    return getid(tipo,'titulo' if tipo=='obras' else 'nome',val)
for ot,oi,tr,dt,di,desc,fonte,a,tempo in R:
    cur.execute('INSERT INTO relacoes(origem_tipo,origem_id,tipo_relacao,destino_tipo,destino_id,descricao,fonte,aula_id,tempo) VALUES(?,?,?,?,?,?,?,?,?)',
        (ot,rid(ot,oi),tr,dt,rid(dt,di),desc,fonte,a,tempo))

# ---------- glosas em português (palavra por palavra) nos versículos estudados ----------
G = {
 'Gn 1:1': {1:'em / princípio',2:'criou',3:'Deus',4:'[marca de objeto direto]',5:'os / céus',6:'e / [marca de objeto direto]',7:'a / terra'},
 'Gn 1:2': {1:'e / a / terra',2:'era',3:'sem forma (tohu)',4:'e / vazia (bohu)',5:'e / trevas (escuridão)',8:'abismo (tehom)',9:'e / Espírito',10:'Deus',11:'pairava / movia-se'},
 'Dt 32:10': {1:'encontrou-o',2:'em / terra',3:'deserto (midbar)',4:'e / em / tohu'},
 'Gn 2:4': {1:'estas',2:'[são] as gerações (toledot)',8:'YHWH',9:'Deus'},
}
for ref,m in G.items():
    v = vid(ref)
    for ordem,g in m.items():
        n = cur.execute('UPDATE palavras_ocorrencias SET traducao_pt=? WHERE versiculo_id=? AND ordem=?',(g,v,ordem)).rowcount
        if not n: print('sem palavra',ref,ordem)
# conferir palavras de Gn 1:2
for r in cur.execute("select p.ordem,p.escrita_original,p.strong_componentes,p.traducao_literal from palavras_ocorrencias p where p.versiculo_id=?",(vid('Gn 1:2'),)): print(r)

# ---------- metadados ----------
meta = {
 'titulo': 'Banco de estudo bíblico — A Bíblia Comentada com Rodrigo Silva (aulas 1-5 de Gênesis)',
 'proprietario': 'Renato Lira',
 'fonte_texto_hebraico': 'Westminster Leningrad Codex via Open Scriptures Hebrew Bible (morphhb).',
 'fonte_texto_grego': 'SBLGNT com morfologia MorphGNT (morphgnt/sblgnt).',
 'fonte_transliteracao_glosas': 'STEPBible TAHOT (Gn-Dt) e TAGNT (NT); demais transliterações geradas de forma simplificada (campo translit_fonte).',
 'fonte_lexico': "Strong's Hebrew/Greek dictionaries (Open Scriptures) e STEPBible TBESH/TBESG.",
 'numeracao': 'Capítulo e versículo na numeração protestante (a do EPUB); ref_hebraica indica a numeração massorética quando difere.',
 'observacao_legendas': 'Legendas geradas automaticamente; formas da legenda preservadas em lexico_mencoes.forma_legenda e correcoes_legenda.',
 'data_criacao': '2026-12-22',
}
for k,vv in meta.items(): cur.execute('INSERT OR REPLACE INTO meta(chave,valor) VALUES(?,?)',(k,vv))
FD = [
 ('EPUB','Texto em português',None,'texto_pt'),
 ('Open Scriptures Hebrew Bible (morphhb)','WLC com lemas Strong e morfologia','https://github.com/openscriptures/morphhb','texto_original AT, palavras'),
 ('MorphGNT SBLGNT','SBLGNT com morfologia','https://github.com/morphgnt/sblgnt','texto_original NT, palavras'),
 ('STEPBible-Data (TAHOT, TAGNT, TBESH, TBESG)','Transliteração, glosas em inglês, léxicos','https://github.com/STEPBible/STEPBible-Data','transliteração, glosas, léxico'),
 ("Open Scriptures Strong's dictionaries",'Dicionários Strong hebraico e grego','https://github.com/openscriptures/strongs','léxico'),
 ('Legendas das aulas 1-5','WebVTT automático do curso','https://app.abibliafalaoficial.com.br/platform','aulas, segmentos, catalogação'),
]
for x in FD: cur.execute('INSERT INTO fontes_dados(nome,descricao,url,uso) VALUES(?,?,?,?)',x)
con.commit()
print('parte 2c ok')
