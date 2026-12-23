#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cataloga entidades, eventos, teorias, paralelos, tags, relações e metadados."""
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

P = [
 ('Moisés','מֹשֶׁה','H4872','biblica','Autor do Gênesis segundo a tradição judaico-cristã; educado na ciência dos egípcios (At 7:22); escreveu no Sinai por volta de 1450 a.C. (aula 1).'),
 ('Jesus Cristo',None,None,'biblica','Referiu-se ao Gênesis como história real escrita por Moisés (aulas 1 e 4); identificado com o reshit e o logos (aula 2).'),
 ('Estêvão',None,None,'biblica','Discurso diante do templo, At 7 (aula 1).'),
 ('Adão','אָדָם','H121','biblica','Primeiro homem; criado do pó da terra (Gn 2:7); comparado a Adapa e Alulim (aula 5).'),
 ('Eva',None,None,'biblica','Criada da costela de Adão (aula 4).'),
 ('Raquel',None,None,'biblica','"Raquel era bela" (Gn 29:17), exemplo de hayah como continuidade de estado (aula 3).'),
 ('Noé',None,None,'biblica','História de Noé, terceira parte do Gênesis (aula 1); dilúvio.'),
 ('Abraão',None,None,'biblica','Quarta parte do Gênesis (aula 1).'),
 ('Isaque',None,None,'biblica','Quinta parte do Gênesis (aula 1).'),
 ('Jacó (Israel)',None,None,'biblica','Sexta parte do Gênesis (aula 1).'),
 ('José',None,None,'biblica','"José do Egito", sétima parte do Gênesis (aula 1).'),
 ('Paulo',None,None,'biblica','Colossenses 1 e Romanos 5 (aulas 2 e 3).'),
 ('João (evangelista)',None,None,'biblica','João 1 e Apocalipse 21 (aulas 2 e 3).'),
 ('Pedro',None,None,'biblica','2 Pedro 3 (aula 3).'),
 ('Jeremias',None,None,'biblica','Jeremias 4:23 (aula 3).'),
 ('Isaías',None,None,'biblica','Isaías 45:18 (aula 3).'),
 ('Davi',None,None,'biblica','Salmo 51 (aula 4).'),
 ('Satanás (Lúcifer)',None,None,'biblica','Rebelião de Lúcifer na teoria da brecha (aula 3).'),
 ('Uni',None,None,'historica','Oficial egípcio por volta de 2400 a.C.; inscrição biográfica com pelo menos quatro estilos (aula 4).'),
 ('Donald Trump',None,None,'historica','Exemplo ilustrativo de descrição formal e íntima da mesma pessoa (aula 4).'),
 ('Roberto Carlos',None,None,'historica','Exemplo de "música de amor" usado por quem diz que poesia não é história (aula 1).'),
 ('Saddam Hussein',None,None,'historica','Menção à Guerra do Golfo para localizar a Mesopotâmia (aula 5).'),
 ('Ptolomeu',None,None,'historica','Época da tradução grega da Bíblia em Alexandria (aula 2).'),
 ('Lucy (Australopithecus)',None,None,'historica','Fóssil citado como exemplo de "pré-adâmico" pela teoria da brecha (aula 3).'),
]
for x in P: cur.execute('INSERT INTO pessoas(nome,nome_original,strong,tipo,descricao) VALUES(?,?,?,?,?)',x)
pid = lambda n: getid('pessoas','nome',n)

L = [
 ('Península do Sinai','Região onde, segundo a tradição, Moisés escreveu os primeiros livros; ali surgiu a escrita proto-alfabética.'),
 ('Monte Sinai (Horebe)','Monte também chamado Horebe por estar na península do Sinai (aula 1).'),
 ('Midiã','Terra onde Moisés pastoreava ovelhas (aula 1).'),
 ('Serabit el-Khadim','Minas na península do Sinai; inscrições proto-sinaíticas (aula 1). Legenda: "Serabit el-Hadim".'),
 ('Negueve','Região atravessada por Israel após sair do Sinai (aula 1).'),
 ('Jordânia','Região mencionada como rota após o Sinai (aula 1).'),
 ('Mar Morto (Qumran)','Local dos manuscritos mais antigos do Gênesis, c. 100 a.C. (aula 1).'),
 ('Egito','Terra onde Moisés foi educado (aula 1); cultura dos pares (aula 4).'),
 ('Suméria','Berço da escrita cuneiforme (aulas 1 e 5).'),
 ('Mesopotâmia','Entre os rios Tigre e Eufrates; "berço da civilização" (aula 5).'),
 ('Rio Tigre',None),('Rio Eufrates',None),
 ('Dilmun','Região suméria associada ao oriente; ali ficaria o paraíso Edin (aula 5).'),
 ('Eridu','Cidade onde "estava a soberania" na Lista Real Suméria (aula 5).'),
 ('Uruk','Cidade do "vaso de Uruk" (aula 5).'),
 ('Alexandria','Judeus de Alexandria traduziram a Bíblia para o grego (aula 2).'),
 ('Biblioteca de Assurbanipal','Onde foi encontrado fragmento do mito de Adapa, séc. VII a.C. (aula 5).'),
 ('Museu Britânico','Guarda o selo sumério do casal, da árvore e da serpente (aula 5).'),
 ('Jardim do Éden','Plantado "na direção do oriente" (Gn 2:8) (aulas 4 e 5).'),
 ('Iraque','Localização atual da Mesopotâmia (aula 5).'),
]
for x in L: cur.execute('INSERT INTO lugares(nome,descricao) VALUES(?,?)',x)
lid_ = lambda n: getid('lugares','nome',n)

PV = [('egípcios',None),('sumérios','Inventaram a escrita cuneiforme, a roda, a cidade murada (aula 5).'),('babilônios',None),('assírios',None),
 ('fenícios','Receberam e difundiram a escrita alfabética (aula 1).'),('gregos',None),('romanos',None),('persas',None),('cananeus',None),
 ('judeus',None),('hindus',None),('incas',None),('astecas',None),('mineiros do Sinai','Trabalhadores simplórios que, segundo a aula 1, desenvolveram a escrita alfabética.'),
 ('latinos','Receberam o alfabeto dos gregos (aula 1).')]
for x in PV: cur.execute('INSERT INTO povos(nome,descricao) VALUES(?,?)',x)

E = [
 ('Henry Rawlinson','Henry Hawlinson','século XIX','Decifrou a escrita cuneiforme (aula 1).'),
 ('Jean-François Champollion','François Champignon','século XIX','Decifrou a escrita egípcia (aula 1).'),
 ('Walter C. Kaiser Jr.','Walter Kaiser Journal','século XX','Especialista em Antigo Testamento; Gn é poético na forma, mas com traços sintáticos de prosa (aula 1).'),
 ('Gordon J. Wenham','Gordon Vanham / Gordon Verham','século XX','Word Biblical Commentary, Gênesis; Gn 1 não é poesia hebraica típica (aulas 1 e 5).'),
 ('Wilhelm Gesenius',None,'século XIX','Gramática hebraica; vav conjuntivo em Gn 1 (aula 1).'),
 ('Umberto Cassuto','Cassuto','século XX','Citado por Wenham (aula 1).'),
 ('Loretz','Loretz','século XX','Citado por Wenham (aula 1).'),
 ('Thomas Chalmers',None,'1780-1847','Propôs a teoria da brecha/intervalo/hiato (aula 3).'),
 ('Charles Darwin',None,'século XIX','Origem das Espécies, posterior a Chalmers (aula 3).'),
 ('C. I. Scofield','Schofield','século XX','Bíblia de referência com leitura "tornou-se" em Gn 1:2 (aula 3).'),
 ('Keil e Delitzsch','Caio Edelite','século XIX','Comentário do Antigo Testamento: tohu vavohu = desperdício e vazio, não devastação (aula 3). Provável identificação.'),
 ('Jean Astruc',None,'século XVIII','Médico francês que primeiro apresentou a ideia da hipótese documentária (aula 4).'),
 ('Julius Wellhausen','Wellhausen','século XIX','Sistematizou e popularizou a hipótese documentária (aula 4).'),
 ('Norman L. Whybray','Norman Wybray','século XX','Introduction to the Pentateuch: não há consenso crítico sobre a formação do Pentateuco (aula 4).'),
 ('Kenneth A. Kitchen','Kenneth Keaton','século XX','Universidade de Liverpool; diferenças estilísticas não provam autores múltiplos (aula 4).'),
 ('Gleason L. Archer','Gleison Asher','século XX','Técnica de recapitulação em Gn 1-2 (aula 4).'),
 ('Friedrich Delitzsch','Friedrich Delitz','século XIX-XX','Babel und Bibel (1902); escola pan-babilônica (aula 5).'),
 ('William W. Hallo','Alu','século XX-XXI','The Context of Scripture; rejeita que o Gênesis seja plágio (aula 5). Provável identificação.'),
]
for x in E: cur.execute('INSERT INTO eruditos(nome,nome_legenda,periodo,descricao) VALUES(?,?,?,?)',x)
eid = lambda n: getid('eruditos','nome',n)
O = [
 ("Gesenius' Hebrew Grammar",'gramática do Gesenius','Wilhelm Gesenius','Citada na aula 1 sobre o vav conjuntivo.'),
 ('Word Biblical Commentary – Genesis','World Biblical Commentary','Gordon J. Wenham','Citado na aula 1.'),
 ('Midrash Rabá (Bereshit Rabá)','Midrash Rabah',None,'Sobre Gn 1:1: a Torá como arquiteto; cita Pv 8:22 (aula 2).'),
 ('Bíblia de Referência Scofield','bíblia de Schofield','C. I. Scofield','Leitura "tornou-se" em Gn 1:2 (aula 3).'),
 ('Comentário Keil-Delitzsch do Antigo Testamento','comentário de Caio Edelite','Keil e Delitzsch','Aula 3. Identificação provável.'),
 ('Introduction to the Pentateuch','Introdução ao Pentateuco','Norman L. Whybray','Aula 4; só em inglês, segundo o professor.'),
 ('A Origem das Espécies',None,'Charles Darwin','Mencionada indiretamente (aula 3).'),
 ('Babel und Bibel','Babel und Bibel','Friedrich Delitzsch','Palestras de 1902 (aula 5).'),
 ('The Context of Scripture','O Contexto das Escrituras','William W. Hallo','Aula 5. Identificação provável.'),
 ('Septuaginta (tradução grega)','tradução grega',None,'Judeus de Alexandria, época de Ptolomeu; deu o nome "Gênesis" (aula 2).'),
 ('Hino Nacional Brasileiro',None,None,'Exemplo de poesia que reflete realidade histórica (aula 1).'),
 ('Dicionário Aurélio',None,None,'Número de palavras do português (aula 2).'),
 ('Dicionário Houaiss','dicionário Sais',None,'Número de palavras do português (aula 2). Identificação provável.'),
]
for t,tl,a,d in O: cur.execute('INSERT INTO obras(titulo,titulo_legenda,autor_id,descricao) VALUES(?,?,?,?)',(t,tl,eid(a) if a else None,d))
oid = lambda t: getid('obras','titulo',t)

EV = [
 ('Criação','Criação dos céus e da terra e dos seres em seis dias, com descanso no sétimo.',None,None,None,1,'princípio'),
 ('Estado inicial da terra (tohu vavohu)','A terra "sem forma e vazia" antes de ser formada e preenchida (Gn 1:2).',None,None,None,2,'criação'),
 ('Criação do ser humano','Homem formado do pó da terra com o fôlego de vida (Gn 1:26-27; 2:7).',None,None,None,3,'criação'),
 ('Jardim do Éden','Deus planta o jardim no Éden, ao oriente (Gn 2:8).',None,None,None,4,'criação'),
 ('Queda (pecado de Adão)','Entrada do pecado e da morte pelo pecado de Adão (Rm 5:12-14); fruto proibido comparado nos mitos (aula 5).',None,None,None,5,'primevos'),
 ('Dilúvio','Dilúvio de Noé; narrativas duplicadas segundo os críticos (aula 4); memória comum nos relatos mesopotâmicos (aula 5).',None,None,None,6,'primevos'),
 ('Dilúvio "de Lúcifer" (teoria da brecha)','Catástrofe hipotética entre Gn 1:1 e 1:2, postulada pela teoria da brecha; rejeitada pelo professor.',None,None,None,None,'hipotético'),
 ('Rebelião de Lúcifer','Queda de Satanás, situada pela teoria da brecha antes de Adão.',None,None,None,None,'hipotético'),
 ('Êxodo e peregrinação no deserto','40 anos de peregrinação; época em que Moisés escreveu (aula 1).','c. século XV a.C.',-1450,-1410,7,'Moisés'),
 ('Travessia do Mar Vermelho','Êx 14 (narrativa) e Êx 15 (poesia), comparados quanto aos verbos (aula 1).',None,None,None,8,'Moisés'),
 ('Escrita do Gênesis por Moisés','Moisés escreve os cinco livros (e provavelmente Jó) na região do Sinai/deserto (aulas 1 e 4).','por volta de 1450 a.C.; século XV a.C.',-1450,-1450,9,'Moisés'),
 ('Surgimento da escrita proto-alfabética no Sinai','Escrita alfabética primitiva desenvolvida por mineiros do Sinai.','aproximadamente 1800 a.C.',-1800,-1800,None,'antiguidade'),
 ('Tradução grega (Septuaginta)','Judeus de Alexandria traduzem a Bíblia para o grego; o livro recebe o nome Gênesis.','época de Ptolomeu, antes de Cristo',None,None,None,'antiguidade'),
 ('Manuscritos do Mar Morto','Descoberta; a cópia mais antiga do Gênesis data de c. 100 a.C.','c. 100 a.C. (cópia); descoberta no século XX',-100,-100,None,'antiguidade'),
 ('Decifração do cuneiforme e dos hieróglifos','Rawlinson (cuneiforme) e Champollion (hieróglifos).','século XIX',1801,1900,None,'moderno'),
 ('Surgimento da teoria da brecha','Thomas Chalmers propõe o intervalo entre Gn 1:1 e 1:2.','início do século XIX',1800,1847,None,'moderno'),
 ('Babel und Bibel','Palestras de Delitzsch afirmando a dependência da Bíblia da literatura mesopotâmica.','1902',1902,1902,None,'moderno'),
 ('Inscrição de Uni','Inscrição biográfica egípcia com vários estilos e um só autor.','por volta de 2400 a.C.',-2400,-2400,None,'antiguidade'),
 ('Novo céu e nova terra','Ap 21:1; 2Pe 3:5-7 (aula 3).',None,None,None,10,'escatologia'),
]
for e in EV: cur.execute('INSERT INTO eventos(nome,descricao,data_citada,ano_inicio,ano_fim,ordem_narrativa,periodo) VALUES(?,?,?,?,?,?,?)',e)
evid = lambda n: getid('eventos','nome',n)
EVV = {
 'Criação': [('Gn 1:1','relato principal'),('Gn 1:2','relato principal'),('Gn 1:3','relato principal'),('Gn 1:4','relato principal'),('Gn 1:31','relato principal'),('Gn 2:1','relato principal'),('Gn 2:2','relato principal'),('Gn 2:3','relato principal'),('Gn 2:4','relato paralelo/recapitulação'),('Êx 20:11','referência'),('Jo 1:1','referência'),('Jo 1:3','referência'),('Cl 1:16','referência'),('Pv 8:22','referência'),('Is 45:18','referência')],
 'Estado inicial da terra (tohu vavohu)': [('Gn 1:2','relato principal'),('Dt 32:10','paralelo de vocabulário'),('Jr 4:23','paralelo de vocabulário'),('Is 45:18','referência')],
 'Criação do ser humano': [('Gn 1:26','relato principal'),('Gn 1:27','relato principal'),('Gn 2:7','relato principal'),('Gn 2:18','relato paralelo'),('Gn 2:19','relato paralelo'),('Gn 2:21','relato paralelo'),('Gn 2:22','relato paralelo')],
 'Jardim do Éden': [('Gn 2:8','relato principal'),('Gn 2:9','relato principal'),('Gn 2:15','relato principal'),('Gn 2:5','relato principal'),('Gn 3:1','relato principal'),('Gn 2:25','relato principal')],
 'Queda (pecado de Adão)': [('Gn 3:6','relato principal'),('Rm 5:12','referência'),('Rm 5:13','referência'),('Rm 5:14','referência')],
 'Dilúvio': [('Gn 6:19','relato principal'),('Gn 7:2','relato principal'),('Gn 6:9','relato principal'),('2Pe 3:6','referência'),('2Pe 3:5','referência')],
 'Travessia do Mar Vermelho': [('Êx 14:21','relato principal'),('Êx 15:1','poesia do mesmo evento')],
 'Novo céu e nova terra': [('Ap 21:1','relato principal'),('2Pe 3:7','referência'),('2Pe 3:5','referência')],
 'Escrita do Gênesis por Moisés': [('At 7:22','referência sobre Moisés')],
}
for ev,lst in EVV.items():
    for ref,papel in lst:
        cur.execute('INSERT OR IGNORE INTO evento_versiculos(evento_id,versiculo_id,papel,fonte) VALUES(?,?,?,?)',(evid(ev),vid(ref),papel,'aulas 1-5; vínculos de versículos do mesmo relato podem ser inferidos'))

D = [
 (1,'00:01:03','Cópia mais antiga do Gênesis, dos manuscritos do Mar Morto','por volta do ano 100 a.C.',-100,None,None),
 (1,'00:07:00','Escrita alfabética no Sinai','aproximadamente 1800 a.C.',-1800,'Surgimento da escrita proto-alfabética no Sinai',None),
 (1,'00:07:05','Moisés no Sinai','por volta de 1450 a.C. (aproximado)',-1450,'Escrita do Gênesis por Moisés','Moisés'),
 (1,'00:09:30','Decifração do cuneiforme e dos hieróglifos','século XIX',1850,'Decifração do cuneiforme e dos hieróglifos',None),
 (1,'00:04:44','Peregrinação pelo deserto','40 anos',None,'Êxodo e peregrinação no deserto','Moisés'),
 (3,'00:01:49','Thomas Chalmers','nasceu em 1780 e faleceu em 1847',1780,'Surgimento da teoria da brecha',None),
 (3,'00:01:08','Surgimento da teoria da brecha','início do século XIX',1800,'Surgimento da teoria da brecha',None),
 (4,'00:01:03','Escrita do Gênesis','século XV antes de Cristo, dependendo da cronologia',-1450,'Escrita do Gênesis por Moisés','Moisés'),
 (4,'00:12:32','Uni, oficial egípcio','por volta de 2.400 a.C.',-2400,'Inscrição de Uni','Uni'),
 (5,'00:12:02','Fragmento do mito de Adapa','sétimo século antes de Cristo',-650,None,None),
 (5,'00:22:07','Babel und Bibel, Delitzsch','1902',1902,'Babel und Bibel',None),
 (5,'00:13:01','Reinado de Alulim na Lista Real Suméria','28 mil anos (segundo a lista)',None,None,None),
]
for a,t,d,dt,ano,ev,pe in D:
    cur.execute('INSERT INTO datas_citadas(aula_id,tempo,descricao,data_texto,ano_aprox,evento_id,pessoa_id) VALUES(?,?,?,?,?,?,?)',(a,t,d,dt,ano,evid(ev) if ev else None,pid(pe) if pe else None))

# genealogias: linha patriarcal do esboço do Gênesis (aula 1) — relações conforme o texto de Gênesis
Gn = [
 ('Adão','Noé','descendente (via Sete e sua linhagem)','Gn 5:28','Gn 5 dá a linhagem Adão→...→Noé; elo resumido'),
 ('Noé','Abraão','descendente (via Sem)','Gn 11:26','Gn 11:10-26 dá a linhagem de Sem até Terá/Abrão; elo resumido'),
 ('Abraão','Isaque','pai/filho','Gn 21:3',None),
 ('Isaque','Jacó (Israel)','pai/filho','Gn 25:26',None),
 ('Jacó (Israel)','José','pai/filho','Gn 30:24',None),
 ('Adão','Eva','marido/mulher','Gn 2:22',None),
]
for p,f,rel,ref,n in Gn:
    cur.execute('INSERT INTO genealogias(pai_id,filho_id,relacao,versiculo_id,fonte,notas) VALUES(?,?,?,?,?,?)',(pid(p),pid(f),rel,vid(ref),'texto de Gênesis (pessoas citadas no esboço da aula 1, 00:09:59)',n))

con.commit()
print('entidades ok')
