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
    if key[0] in 'HG' and key[1:].isdigit():
        return getid('lexico','strong',key)
    return getid('lexico','lema',key)

T = [
 ('Autoria mosaica do Gênesis','tradição judaico-cristã','tradição antiga; consenso até a modernidade','Moisés escreveu o Gênesis (e o Pentateuco), por volta do século XV a.C., na região do Sinai.','defende','Gênesis é história real escrita por Moisés; negar isso é "corrigir o próprio Jesus".',1),
 ('Crítica da autoria mosaica (compilação na monarquia)','críticos modernos, judeus e cristãos','modernidade','O Gênesis seria um compilado de documentos organizado durante a monarquia de Israel, sem relação com Moisés, talvez personagem lendária.','rejeita','Estilo compatível com o fim do Bronze; escrita já existente e alfabeto anterior; Jesus e o NT tratam Gn como história de Moisés.',1),
 ('Gênesis 1 como poesia sem valor histórico','objeção popular (ex.: jovem num encontro do Creation Research)','contemporânea','Gn 1 seria poesia e, por isso, não história real.','rejeita','Poesia pode refletir realidade (Hino Nacional); Gn 1 mistura poesia e prosa e tem marcas de narrativa histórica.',1),
 ('Leitura cristológica de Bereshit (reshit = Cristo)','Midrash Rabá (leitura judaica: a Torá como arquiteto); leitura cristã apresentada pelo professor','rabínica / cristã','Bereshit não traz artigo porque "princípio" é nome próprio: um arquiteto pessoal por meio de quem Deus criou; para os judeus a Torá, para os cristãos Cristo, o Verbo (Jo 1; Cl 1).','defende','"Reshit, em hebraico. Princípio. Jesus para nós."',2),
 ('Teoria da brecha (intervalo, hiato)','Thomas Chalmers (1780-1847)','início do século XIX','Haveria um intervalo de bilhões de anos entre Gn 1:1 e 1:2; uma criação anterior, com pré-adâmicos e dinossauros, teria sido destruída após a rebelião de Lúcifer; Gn 1:2 seria "a terra tornou-se sem forma e vazia" e descreveria uma recriação.','rejeita','Vav disjuntivo indica parêntese; hayetah = "era"; tohu = vazio/desabitado; silêncio bíblico; Êx 20:11; morte após o pecado (Rm 5:12-14); Ap 21:1 e 2Pe 3.',3),
 ('Dia-era (dias da criação como longas eras)','mencionada como posição associada à brecha','moderna','Os dias da recriação seriam eras.','rejeita','Com número ordinal antes de yom, trata-se geralmente de dia literal de 24 horas.',3),
 ('Hipótese documentária (JEDP)','Jean Astruc; sistematizada por Julius Wellhausen','séculos XVIII-XIX','O Pentateuco seria junção de documentos: javista (J), eloísta (E), deuteronomista (D) e sacerdotal (P), distinguidos pelos nomes divinos, estilo e supostas contradições.','rejeita','Falta consenso entre críticos (Whybray); estilo e nomes divinos variam por intenção teológica (Kitchen, inscrição de Uni); não há contradições reais; duplicidade é recapitulação/paralelismo.',4),
 ('Gênesis como criação lendária','opositores antigos da historicidade bíblica','antes/junto da hipótese documentária','O Gênesis seria uma criação literária lendária do autor bíblico.','rejeita','Tese anterior, substituída pela do plágio após as descobertas arqueológicas.',5),
 ('Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','Friedrich Delitzsch (Babel und Bibel, 1902) e escola pan-babilônica','1902 em diante','O autor bíblico teria copiado/plagiado os mitos mesopotâmicos (Enuma Elish, Gilgamesh etc.).','rejeita','Diferenças centrais (monoteísmo, Deus anterior ao universo, propósito do homem, jardim como dádiva); o plágio costuma ampliar e o Gênesis é mais simples; motivações antissemitas de Delitzsch; Hallo e Wenham.',5),
 ('Memória histórica comum (Gênesis e mitos remetem ao mesmo evento)','"tese hoje mais em voga entre muitos círculos acadêmicos", segundo o professor','contemporânea','As semelhanças mostram que Gênesis e mitos apontam para o mesmo evento histórico original; os mitos o deturpam, o Gênesis (Moisés, inspirado) o preserva.','defende','Analogia da nota falsificada: só se falsifica o que é verdadeiro.',5),
]
for n,outros,prop,tese,pos,obs,aula in T:
    cur.execute('INSERT INTO teorias(nome,outros_nomes,proponente,tese,posicao_professor,aula_principal) VALUES(?,?,?,?,?,?)',(n,outros,prop,tese,pos+' — '+obs,aula))
tid = lambda n: getid('teorias','nome',n)
TA = [
 ('Autoria mosaica do Gênesis','pro','Estilo da escrita parecido com línguas do final do Bronze (ugarítico, babilônio, sumério), diferente de neoacadiano, persa ou grego.',1,'00:02:36'),
 ('Autoria mosaica do Gênesis','pro','Na época de Moisés já havia escrita sofisticada: sumeriano (poesias, leis, códigos, recibos) e egípcio.',1,'00:03:14'),
 ('Autoria mosaica do Gênesis','pro','O alfabeto é pelo menos cinco séculos anterior ao alfabeto fenício; a escrita proto-alfabética do Sinai (c. 1800 a.C.) já existia antes de Moisés (c. 1450 a.C.).',1,'00:03:42'),
 ('Autoria mosaica do Gênesis','pro','Moisés foi educado em toda a ciência dos egípcios (At 7:22), logo sabia ler e escrever.',1,'00:05:20'),
 ('Autoria mosaica do Gênesis','pro','Marcas de narrativa histórica: vav conjuntivo, distribuição de verbos finitos semelhante a Êx 14 e diferente de Êx 15, fórmula toledot.',1,'00:16:08'),
 ('Autoria mosaica do Gênesis','pro','Pelo menos 25 passagens do NT referem-se aos primeiros capítulos do Gênesis como história real escrita por Moisés; o próprio Jesus.',1,'00:20:54'),
 ('Crítica da autoria mosaica (compilação na monarquia)','descricao','Não haveria escrita sofisticada nem alfabeto na época de Moisés.',1,'00:02:36'),
 ('Gênesis 1 como poesia sem valor histórico','descricao','O texto parece poético ("A terra era sem forma e vazia..."); poesia não seria história.',1,'00:10:57'),
 ('Gênesis 1 como poesia sem valor histórico','contra','O Hino Nacional é poesia e reflete realidade histórica.',1,'00:11:51'),
 ('Gênesis 1 como poesia sem valor histórico','contra','Kaiser: poético na forma, mas com formas sintáticas próprias da prosa. Wenham: não é poesia hebraica típica.',1,'00:14:27'),
 ('Gênesis 1 como poesia sem valor histórico','contra','Gesenius: uso abundante do vav conjuntivo, típico de narrativa.',1,'00:16:08'),
 ('Leitura cristológica de Bereshit (reshit = Cristo)','pro','Sem artigo, be-reshit seria "em um princípio"; a ausência de artigo se explica se for nome próprio.',2,'00:10:14'),
 ('Leitura cristológica de Bereshit (reshit = Cristo)','pro','Midrash Rabá: Deus consultou a Torá e criou o mundo; o "princípio" é o arquiteto.',2,'00:11:29'),
 ('Leitura cristológica de Bereshit (reshit = Cristo)','pro','Paulo aplica a Cristo os sentidos de reshit: primogênito, primeiro, cabeça, princípio, primazia (Cl 1:15-18).',2,'00:17:11'),
 ('Leitura cristológica de Bereshit (reshit = Cristo)','pro','João 1:1-3, 14: o "princípio" é o Verbo, que estava com Deus, era Deus e se fez carne.',2,'00:19:46'),
 ('Teoria da brecha (intervalo, hiato)','descricao','Vav disjuntivo em Gn 1:2 indicaria mudança de situação.',3,'00:10:22'),
 ('Teoria da brecha (intervalo, hiato)','descricao','Hayetah deveria ser traduzido "tornou-se".',3,'00:11:09'),
 ('Teoria da brecha (intervalo, hiato)','descricao','Tohu vavohu implicaria degeneração da criação original; Jr 4:23 usa a expressão em contexto de juízo.',3,'00:11:27'),
 ('Teoria da brecha (intervalo, hiato)','contra','Se houvesse sequência cronológica, o vav teria de ser conjuntivo; sendo disjuntivo, indica parêntese.',3,'00:12:01'),
 ('Teoria da brecha (intervalo, hiato)','contra','Hayah só é "tornou-se" quando há mudança óbvia de estado (Gn 2:7); em Gn 29:17 é "era".',3,'00:13:03'),
 ('Teoria da brecha (intervalo, hiato)','contra','Tohu em Dt 32:10 está em paralelo com midbar: lugar desabitado, não devastado.',3,'00:14:56'),
 ('Teoria da brecha (intervalo, hiato)','contra','Jr 4:23 descreve poeticamente o juízo como retorno ao estado original; Is 45:18: Deus não criou a terra para ser tohu, mas para ser habitada.',3,'00:16:57'),
 ('Teoria da brecha (intervalo, hiato)','contra','Silêncio bíblico sobre uma população anterior a Adão.',3,'00:20:02'),
 ('Teoria da brecha (intervalo, hiato)','contra','Êx 20:11: em seis dias o Senhor fez céus, terra, mar e tudo o que neles há; nada de criação prévia destruída.',3,'00:20:34'),
 ('Teoria da brecha (intervalo, hiato)','contra','Rm 5:12-14: a morte entrou pelo pecado de Adão.',3,'00:21:04'),
 ('Teoria da brecha (intervalo, hiato)','contra','Ap 21:1 e 2Pe 3:5-7 falam do "primeiro" céu e da "primeira" terra, não de um segundo.',3,'00:22:31'),
 ('Dia-era (dias da criação como longas eras)','contra','Ordinal antes de yom indica dia literal de 24 horas.',3,'00:08:18'),
 ('Hipótese documentária (JEDP)','descricao','Gn 1 chama o Criador de Elohim; a partir de Gn 2:4, YHWH Elohim: indício de autores diferentes.',4,'00:05:37'),
 ('Hipótese documentária (JEDP)','descricao','Supostas contradições: ordem animais/homem; homem e mulher simultâneos ou sucessivos; vegetação; animais limpos dois ou sete.',4,'00:07:32'),
 ('Hipótese documentária (JEDP)','contra','Whybray: nenhum consenso sobre quando, como e por quem o Pentateuco tomou forma; datas diferem em mais de 500 anos.',4,'00:10:22'),
 ('Hipótese documentária (JEDP)','contra','Kitchen: diferenças de estilo podem refletir o assunto; inscrição de Uni (c. 2400 a.C.) tem quatro estilos e um só autor.',4,'00:11:41'),
 ('Hipótese documentária (JEDP)','contra','Documentos egípcios nomeiam Rá de quatro maneiras para destacar facetas da divindade.',4,'00:12:44'),
 ('Hipótese documentária (JEDP)','contra','Gn 1 mostra Deus transcendente e Gn 2 Deus íntimo: facetas transcendente e imanente do mesmo Deus.',4,'00:14:17'),
 ('Hipótese documentária (JEDP)','contra','Gn 1:11-12 trata da vegetação geral; Gn 2:5 da vegetação cultivada do jardim.',4,'00:16:50'),
 ('Hipótese documentária (JEDP)','contra','Gn 2:19: "havendo formado" os animais, Deus os trouxe a Adão; não os criou depois.',4,'00:19:01'),
 ('Hipótese documentária (JEDP)','contra','Archer: técnica de recapitulação; relatos em pares são estilo do antigo Oriente (Egito, poesia hebraica, Sl 51, Enki e Ninmah).',4,'00:19:59'),
 ('Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','descricao','Semelhanças: sete partes, homem na sexta, Dilmun/Edin e Éden ao oriente, fruto proibido, dilúvio, selo do casal e da serpente, homem do barro, longevidade antes e depois do dilúvio.',5,'00:05:20'),
 ('Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','contra','Diferenças: monoteísmo; Deus antecede o universo; criação por ato de graça; astros desmistificados; natureza criada; jardim dado à humanidade.',5,'00:17:41'),
 ('Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','contra','Um mito que plagia outro costuma ampliar e sofisticar; o Gênesis é mais simples e sintético.',5,'00:21:08'),
 ('Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)','contra','Delitzsch tinha motivação antissemita; especialistas atuais (Hallo, Wenham) rejeitam o plágio.',5,'00:22:22'),
 ('Memória histórica comum (Gênesis e mitos remetem ao mesmo evento)','pro','Ninguém falsifica uma nota de 3 dólares: o falso imita o verdadeiro; os mitos deturpam uma história real preservada no Gênesis.',5,'00:25:27'),
]
for t,lado,arg,a,tempo in TA:
    cur.execute('INSERT INTO teoria_argumentos(teoria_id,lado,argumento,aula_id,tempo) VALUES(?,?,?,?,?)',(tid(t),lado,arg,a,tempo))
TV = {
 'Autoria mosaica do Gênesis': ['At 7:22','Gn 1:8','Gn 1:13','Gn 2:4'],
 'Gênesis 1 como poesia sem valor histórico': ['Gn 1:1','Gn 1:2','Gn 1:3'],
 'Leitura cristológica de Bereshit (reshit = Cristo)': ['Gn 1:1','Pv 8:22','Pv 8:30','Cl 1:15','Cl 1:16','Cl 1:17','Cl 1:18','Jo 1:1','Jo 1:2','Jo 1:3','Jo 1:14'],
 'Teoria da brecha (intervalo, hiato)': ['Gn 1:1','Gn 1:2','Gn 2:7','Gn 29:17','Dt 32:10','Jr 4:23','Is 45:18','Gn 1:31','Êx 20:11','Rm 5:12','Rm 5:13','Rm 5:14','Ap 21:1','2Pe 3:5','2Pe 3:6','2Pe 3:7'],
 'Hipótese documentária (JEDP)': ['Gn 1:1','Gn 1:3','Gn 1:11','Gn 1:12','Gn 1:25','Gn 1:26','Gn 1:27','Gn 2:4','Gn 2:5','Gn 2:7','Gn 2:18','Gn 2:19','Gn 6:19','Gn 7:2','Sl 51:3'],
 'Gênesis como plágio dos mitos mesopotâmicos (pan-babilonismo)': ['Gn 1:1','Gn 1:2','Gn 2:7','Gn 2:8','Gn 2:25','Gn 3:1','Gn 1:27'],
 'Memória histórica comum (Gênesis e mitos remetem ao mesmo evento)': ['Gn 2:8'],
}
for t,refs in TV.items():
    for r in refs:
        cur.execute('INSERT OR IGNORE INTO teoria_versiculos(teoria_id,versiculo_id,uso) VALUES(?,?,?)',(tid(t),vid(r),'citado/usado na discussão'))

PAR = [
 ('Mitos egípcios da criação','egípcia','mito','Versões politeístas; criação a partir do deus Atum; Khnum molda o homem no torno de oleiro.',None),
 ('Zep tepi (tempos primordiais egípcios)','egípcia','expressão','"Primeira ocasião", escrita com cabeça humana; comparada a reshit.',None),
 ('Epopeia de Gilgamesh','mesopotâmica','épico','Citada como mito de criação/dilúvio que não transforma vidas como a Bíblia.',None),
 ('Dilmun e Edin (paraíso sumério)','suméria','tradição','Sobreviventes do dilúvio descendentes de quem morava em Dilmun, onde havia o paraíso Edin/Edenu.',None),
 ('Enuma Elish','babilônica','poema de criação','Sete tábuas; "quando nas alturas"; Tiamat; homem criado no sexto tablete.',None),
 ('Selo sumério do casal, da árvore e da serpente','suméria','selo cilíndrico','Casal diante de árvore com serpente; Museu Britânico.',None),
 ('Mito de Adapa','mesopotâmica','mito','Adapa criado do barro; fragmento da biblioteca de Assurbanipal, séc. VII a.C.',"séc. VII a.C."),
 ('Vaso de Uruk','suméria','artefato','Humanidade trabalhando no paraíso para os deuses; nudez sem vergonha.',None),
 ('Lista Real Suméria','suméria','lista real','Reis antediluvianos com reinados enormes; "então veio o dilúvio"; longevidade cai depois.',None),
 ('Khnum e a criação do homem','egípcia','mito/iconografia','Khnum molda o homem do barro na roda de oleiro; outra divindade dá o fôlego (ankh).',None),
 ('Anunnaki criando o primeiro ser humano','mesopotâmica','mito',None,None),
 ('Prometeu e Atena','grega','mito','Criação do primeiro ser humano do pó da terra. Legenda: "Proteus e Atena".',None),
 ('Atrahasis','babilônica','épico','Criação e dilúvio; humanos criados de barro com sangue divino para trabalhar para os deuses.',None),
 ('Enki e Ninmah','suméria','mito','Relato de criação contado em pares/duplicidade (aula 4).',None),
 ('Relatos de criação egípcios em pares','egípcia','mito','Criação geral seguida de criação específica de Khnum.',None),
 ('Inscrição biográfica de Uni','egípcia','inscrição','Pelo menos quatro estilos no mesmo documento, um só autor.',"c. 2400 a.C."),
 ('Mitos gregos, cananeus, sumérios e egípcios (deuses filhos do universo)','diversas','mito','Forças eternas ou autogeradas precedem os deuses; contraste com o Gênesis (aula 2).',None),
]
for x in PAR: cur.execute('INSERT INTO paralelos_extrabiblicos(nome,cultura,tipo,descricao,datacao) VALUES(?,?,?,?,?)',x)
parid = lambda n: getid('paralelos_extrabiblicos','nome',n)
PVS = [
 ('Zep tepi (tempos primordiais egípcios)','Gn 1:1','ideia de "primeiro/princípio" ligada à cabeça',None),
 ('Dilmun e Edin (paraíso sumério)','Gn 2:8','Edin/Edenu parecido com Éden; Dilmun = oriente, como "na direção do oriente"','o paraíso sumério é dos deuses'),
 ('Enuma Elish','Gn 1:1','abertura mencionando céu e terra; sete partes','no Enuma Elish um espírito divino coexiste com a matéria; no Gênesis Deus cria'),
 ('Enuma Elish','Gn 1:2','trevas e caos; tehom comparado foneticamente a Tiamat','Tiamat é dragão caótico; muitos negam relação'),
 ('Enuma Elish','Gn 1:3','criação da luz',None),
 ('Enuma Elish','Gn 1:6','firmamento',None),
 ('Enuma Elish','Gn 1:9','terra seca',None),
 ('Enuma Elish','Gn 1:14','luminares',None),
 ('Enuma Elish','Gn 1:26','homem criado na sexta parte','homem criado do sangue de Kingu misturado com barro'),
 ('Enuma Elish','Gn 2:2','sétima parte: descanso/celebração',None),
 ('Selo sumério do casal, da árvore e da serpente','Gn 3:1','casal, árvore e serpente',None),
 ('Mito de Adapa','Gn 2:7','criado do barro; fôlego de vida; possível semelhança fonética Adapa/Adão',None),
 ('Vaso de Uruk','Gn 2:25','nudez sem vergonha','humanidade trabalhando para os deuses'),
 ('Lista Real Suméria','Gn 5:1','longevidade alta antes do dilúvio e queda depois; Alulim associado por alguns a Adão',None),
 ('Khnum e a criação do homem','Gn 2:7','homem formado do barro e recebe o fôlego',None),
 ('Atrahasis','Gn 2:8','jardim/paraíso','paraíso para deleite dos deuses; homem como servo'),
 ('Atrahasis','Gn 2:7','formação do homem', 'barro misturado com sangue divino'),
 ('Enki e Ninmah','Gn 2:4','relato em duplicidade/pares',None),
 ('Relatos de criação egípcios em pares','Gn 2:4','criação geral seguida de criação específica',None),
 ('Mitos gregos, cananeus, sumérios e egípcios (deuses filhos do universo)','Gn 1:1','—','nos mitos o universo antecede os deuses; no Gênesis Deus antecede o universo'),
]
for p,r,s,d in PVS:
    cur.execute('INSERT OR IGNORE INTO paralelo_versiculos(paralelo_id,versiculo_id,semelhanca,diferenca) VALUES(?,?,?,?)',(parid(p),vid(r),s,d))

EST = [
 (1,'Criação','Gn 1:1','Gn 2:3'),
 (2,'História de Adão e Eva','Gn 2:4','Gn 5:1'),
 (3,'História de Noé',None,None),
 (4,'História de Abraão',None,None),
 (5,'História de Isaque',None,None),
 (6,'História de Jacó',None,None),
 (7,'História de José do Egito',None,None),
]
for o,n,ri,rf in EST:
    cur.execute('INSERT INTO estruturas_literarias(livro_id,ordem,nome,ref_inicio,ref_fim,aula_id,tempo,notas) VALUES(1,?,?,?,?,1,?,?)',(o,n,ri,rf,'00:09:59','Divisão em sete partes dada na aula 1; limites de capítulos só indicados quando seguros (os toledot marcam as seções, mas a aula não deu os limites).'))
con.commit()
print('teorias/paralelos ok')
