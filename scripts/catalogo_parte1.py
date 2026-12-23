#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cataloga as aulas 1-5: versículos, léxico, entidades, teorias, tags, relações."""
import sqlite3
con = sqlite3.connect('/workspace/biblia/biblia_estudo.sqlite'); cur = con.cursor()
cur.execute('PRAGMA foreign_keys=ON')

def vid(ref):
    r = cur.execute('select id from versiculos where ref=?', (ref,)).fetchone()
    if not r: raise SystemExit('REF INEXISTENTE: '+ref)
    return r[0]

# limpar catalogação anterior (permite reexecutar)
for t in ['aula_versiculos','lexico_mencoes','correcoes_legenda','aula_entidades','datas_citadas','genealogias','teoria_argumentos','teoria_versiculos','paralelo_versiculos','estruturas_literarias','tag_links','relacoes','evento_versiculos','notas_estudo','tags','teorias','paralelos_extrabiblicos','eventos','pessoas','lugares','povos','obras','eruditos']:
    cur.execute(f'DELETE FROM {t}')
cur.execute("DELETE FROM lexico WHERE strong IS NULL")
cur.execute("UPDATE lexico SET sentidos_pt=NULL, notas=NULL")
cur.execute("UPDATE palavras_ocorrencias SET traducao_pt=NULL")

# ---------------- versículos por aula ----------------
# (aula, ref, tempo, modo, ref_como_dita, observacao)
AV = [
 # Aula 1
 (1,'At 7:22','00:05:28','lido','Atos dos Apóstolos, capítulo 7, versículo 22','Discurso de Estêvão: Moisés instruído em toda a ciência dos egípcios.'),
 (1,'Gn 1:1','00:10:57','citado','No princípio, criou Deus os céus e a terra','Citado como exemplo do tom poético de Gênesis 1.'),
 (1,'Gn 1:2','00:10:57','citado','A terra era sem forma e vazia...','Idem.'),
 (1,'Gn 1:3','00:10:57','citado','Então, Deus disse, Haja luz e houve luz.','Idem; "E disse Deus" = vayomer Elohim (00:17:09).'),
 (1,'Gn 1:8','00:16:35','mencionado','Gênesis 1, verso 8','Exemplo de versículo iniciado por vav.'),
 (1,'Gn 1:13','00:16:35','mencionado','1, verso 13','Exemplo de versículo iniciado por vav.'),
 (1,'Êx 14:1','00:18:49','mencionado','Êxodo capítulo 14','Capítulo inteiro: narrativa da passagem pelo mar, muitos verbos no pretérito. Ligado ao capítulo.'),
 (1,'Êx 15:1','00:19:11','mencionado','Êxodo capítulo 15','Capítulo inteiro: poesia do mesmo evento, mais verbos imperfeitos. Ligado ao capítulo.'),
 (1,'Gn 1:11','00:20:54','mencionado','Gênesis capítulo 1, versículo 11','PROBLEMA: diz que "no Novo Testamento, Gênesis capítulo 1, versículo 11, é tratado como narrativa histórica". Referência provavelmente equivocada na fala/legenda (talvez Gn 1 em geral). Não verificado.'),
 # Aula 2
 (2,'Gn 1:1','00:07:00','analisado_palavra_por_palavra','Bereshit, No Princípio, Bará Elohim...','Análise palavra por palavra de Gn 1:1.'),
 (2,'Pv 8:22','00:12:14','citado','O Senhor me fez como o início do seu caminho. Provérbios 8, 22','Citado dentro da leitura do Midrash Rabá sobre Gn 1:1.'),
 (2,'Pv 8:30','00:11:29','referencia_inferida','Amon é um termo hebraico para trabalhador','O Midrash liga "amon" (Pv 8:30) à Torá como instrumento/arquiteto da criação. O versículo não é citado pelo número.'),
 (2,'Cl 1:15','00:17:11','lido','Colossenses, capítulo 1, versículo 19 ... ele é a imagem do Deus invisível, o primogênito de toda a criação','A leitura anunciada como "versículo 19" começa em Cl 1:15.'),
 (2,'Cl 1:16','00:17:11','lido','Pois nele foram criadas todas as coisas...','Continuação da leitura de Cl 1.'),
 (2,'Cl 1:17','00:18:18','lido','Ele é antes de todas as coisas...','Continuação.'),
 (2,'Cl 1:18','00:18:47','lido','Ele é a cabeça do corpo que é a igreja... primazia','Continuação.'),
 (2,'Cl 1:19','00:16:36','mencionado','Colossenses, capítulo 1, versículo 19','Versículo anunciado; o conteúdo lido corresponde a Cl 1:15-18.'),
 (2,'Jo 1:1','00:19:46','lido','no princípio era o verbo...','João identifica o "princípio" de Gênesis com o Verbo.'),
 (2,'Jo 1:2','00:20:44','lido','o verbo estava no princípio com Deus',None),
 (2,'Jo 1:3','00:20:44','lido','Todas as coisas foram feitas por ele...',' '),
 (2,'Jo 1:14','00:20:44','lido','o verbo... se fez carne e habitou no meio de nós','Inclui "unigênito do Pai".'),
 # Aula 3
 (3,'Gn 1:1','00:01:08','lido','No princípio, criou Deus os céus e a terra.',None),
 (3,'Gn 1:2','00:01:08','analisado_palavra_por_palavra','A terra era sem forma e vazia...','Análise de vav, hayetah e tohu vavohu.'),
 (3,'Gn 2:7','00:13:31','citado','Gênesis capítulo 2, versículo 7','Exemplo em que hayah indica mudança de estado ("tornou-se alma vivente").'),
 (3,'Gn 29:17','00:13:31','citado','Gênesis capítulo 29, verso 17','Exemplo em que hayah indica continuidade de estado ("Raquel era bela").'),
 (3,'Dt 32:10','00:14:56','analisado_palavra_por_palavra','Deuteronômio capítulo 32, versículo 10','tohu em paralelo com midbar (deserto).'),
 (3,'Jr 4:23','00:16:13','citado','Jeremias capítulo 4, verso 23','Objeção dos defensores da brecha: tohu vavohu em contexto de juízo.'),
 (3,'Is 45:18','00:17:15','citado','Isaías 45, verso 18','Deus não criou a terra para ser vazia (tohu), mas para ser habitada.'),
 (3,'Gn 1:31','00:20:34','referencia_inferida','e eis que tudo era muito bom','Citação sem número; corresponde a Gn 1:31.'),
 (3,'Êx 20:11','00:20:34','citado','Gênesis capítulo 20, versículo 11 ... Não há em Êxodo capítulo 20, versículo 11','A fala diz primeiro "Gênesis", depois se corrige para Êxodo 20:11.'),
 (3,'Rm 5:12','00:21:04','lido','Romanos capítulo 5, versículos 12 a 14','A morte entrou pelo pecado de Adão.'),
 (3,'Rm 5:13','00:21:33','lido','Romanos capítulo 5, versículos 12 a 14',None),
 (3,'Rm 5:14','00:21:33','lido','Romanos capítulo 5, versículos 12 a 14',None),
 (3,'Ap 21:1','00:22:41','citado','Apocalipse capítulo 21, versículo 1','"o primeiro céu e a primeira terra passaram".'),
 (3,'2Pe 3:5','00:22:58','mencionado','Segundo Pedro capítulo 3, versículo 5 a 7',None),
 (3,'2Pe 3:6','00:22:58','mencionado','Segundo Pedro capítulo 3, versículo 5 a 7',None),
 (3,'2Pe 3:7','00:22:58','mencionado','Segundo Pedro capítulo 3, versículo 5 a 7',None),
 # Aula 4
 (4,'Gn 1:1','00:03:39','lido','No princípio, criou Deus os céus e a terra.',None),
 (4,'Gn 1:3','00:03:39','lido','E Deus disse, haja luz.',None),
 (4,'Gn 1:6','00:03:39','mencionado','verso 6. E Deus disse.',None),
 (4,'Gn 1:7','00:03:39','mencionado','Verso 7. E Deus fez.',None),
 (4,'Gn 1:8','00:03:39','mencionado','verso 8. E Deus disse.',None),
 (4,'Gn 1:9','00:03:39','mencionado','verso 9. E Deus disse.',None),
 (4,'Gn 1:10','00:03:39','mencionado','verso 10. Deus chamou.',None),
 (4,'Gn 2:4','00:04:06','lido','Esta é a gênese do céu e da terra quando foram criados. Quando o Senhor Deus os criou.','Mudança de "Deus" para "Senhor Deus" (YHWH Elohim); fórmula toledot.'),
 (4,'Gn 2:5','00:04:06','lido','E não havia ainda planta do campo na terra...','Vegetação que requer cultivo humano, segundo o professor.'),
 (4,'Gn 2:6','00:18:04','lido','Mas uma neblina subia da terra e regava toda a superfície do solo.',None),
 (4,'Gn 2:7','00:04:35','lido','Então o Senhor Deus formou o homem do pó da terra.',None),
 (4,'Gn 2:8','00:04:35','lido','E o Senhor Deus plantou o jardim do Éden.',None),
 (4,'Gn 2:9','00:04:35','mencionado','Verso 9. Do solo o Senhor Deus.',None),
 (4,'Gn 1:25','00:07:32','citado','Deus, Elohim, fez as feras segundo a sua espécie...','Animais antes do homem em Gn 1.'),
 (4,'Gn 1:26','00:07:32','citado','E Deus, Elohim, disse, façamos o homem a nossa imagem.',None),
 (4,'Gn 1:27','00:08:31','citado','Gênesis capítulo 1, verso 27','Homem e mulher criados simultaneamente, segundo a leitura dos críticos.'),
 (4,'Gn 2:18','00:08:02','lido','Verso 18, Gênesis 2, 18','"Não é bom que o homem esteja só".'),
 (4,'Gn 2:19','00:08:02','lido','Yahweh, Deus, modelou então do solo todas as feras...','Forma verbal entendida como "havendo formado" (anterioridade).'),
 (4,'Gn 6:19','00:09:39','citado','capítulo 6 de Gênesis, versículo 20. Perdão, versículo 19.','Dois de cada espécie. A fala corrige 20 para 19.'),
 (4,'Gn 6:20','00:09:39','mencionado','versículo 20. Perdão, versículo 19.',None),
 (4,'Gn 7:2','00:09:39','referencia_inferida','quando você já vai para Gênesis, capítulo 7 ... dos limpos são sete pares','Versículo não numerado; Gn 7:2 fala de sete pares dos animais limpos.'),
 (4,'Gn 1:11','00:17:17','lido','Gênesis capítulo 1, versos 11 e 12','Vegetação em geral.'),
 (4,'Gn 1:12','00:16:50','mencionado','Gênesis capítulo 1, versos 11 e 12',None),
 (4,'Sl 51:3','00:21:56','lido','Salmo 51 ... Verso 1. Compadece-te de mim, ó Deus...','Numeração da fala/português: Sl 51:1 = hebraico Sl 51:3 (a superscrição ocupa 51:1-2 no hebraico).'),
 (4,'Sl 51:4','00:22:38','referencia_inferida','lava-me da minha iniquidade... purifica-me do meu pecado','Paralelismo; versículo não numerado na fala.'),
 (4,'Sl 51:5','00:22:38','referencia_inferida','Pequei contra ti e contra ti somente.',None),
 (4,'Sl 51:7','00:22:38','referencia_inferida','Eu nasci em iniquidade. Em pecado me concebeu minha mãe.','Numeração portuguesa Sl 51:5 = hebraico 51:7. Inferido pelo conteúdo.'),
 # Aula 5
 (5,'Gn 2:8','00:05:53','citado','Gênesis capítulo 2, versículo 8','Jardim no Éden, "na direção do oriente".'),
 (5,'Gn 1:1','00:09:07','citado','Gênesis, no princípio, criou Deus os céus e a terra.','Comparação com a abertura do Enuma Elish.'),
 (5,'Gn 1:2','00:09:10','citado','A terra, porém, era sem forma e vazia.',None),
 (5,'Gn 2:7','00:11:27','referencia_inferida','Adão também criado do pó da terra','Comparação com Adapa criado do barro.'),
 (5,'Gn 2:25','00:12:14','referencia_inferida','Adão e Eva estavam nus ... e eles não se envergonhavam','Comparação com o vaso de Uruk.'),
 (5,'Gn 3:1','00:10:55','referencia_inferida','Parece muito com o relato de Gênesis, capítulo 3','Selo sumério com casal, árvore e serpente.'),
 (5,'Gn 1:27','00:17:11','referencia_inferida','o ser humano é feito a imagem e semelhança de Deus',None),
 (5,'Gn 2:15','00:16:11','referencia_inferida','Deus cria o jardim para Adão e Eva morarem nele','Inferido; o jardim como dádiva.'),
]
for a,ref,t,modo,rd,obs in AV:
    cur.execute('INSERT OR IGNORE INTO aula_versiculos(aula_id,versiculo_id,tempo,modo,ref_como_dita,observacao) VALUES(?,?,?,?,?,?)',(a,vid(ref),t,modo,rd,obs))

# ---------------- léxico: termos das aulas ----------------
# strong -> (lema usual, sentidos_pt, notas)
LEX = {
 'H7225': ('reshit','princípio; cabeça; primazia; primogênito; primeiro (sentidos dados na aula 2, 00:16:00)','Strong: "the first, in place, time, order or rank (specifically, a firstfruit)".'),
 'H1254': ('bara','criar (usado para a ação divina de criar)','Gn 1:1.'),
 'H430': ('Elohim','Deus','Nome do Criador em Gn 1.'),
 'H853': ('et','partícula que marca o objeto direto (não se traduz)','Et... ve\'et em Gn 1:1.'),
 'H8064': ('shamayim','céus','Com artigo: hashamayim.'),
 'H776': ('erets','terra','Com artigo: ha\'arets.'),
 'H9003': ('be-','preposição: em; (aula 2) também "em meio a, por meio de, com" na leitura cristológica','Prefixo; código de prefixo do STEPBible.'),
 'H9009': ('ha-','artigo definido: o/a','Prefixo.'),
 'H9002': ('ve-/va-','conjunção: e (vav conjuntivo/consecutivo; vav disjuntivo)','Prefixo. Aulas 1, 3 e 4.'),
 'H3068': ('YHWH (Yahweh)','SENHOR; tetragrama, nome sagrado de Deus','Lido como "Hashem" pelos judeus (aula 4).'),
 'H8435': ('toledot','gerações; "estas são as gerações" (elleh toledot)','Fórmula de narrativa histórica segundo a aula 1.'),
 'H428': ('elleh','estes/estas','Em "elleh toledot".'),
 'H559': ('amar','dizer','vayomer = "e disse".'),
 'H1961': ('hayah','ser, estar; ocasionalmente "tornar-se" quando há mudança óbvia de estado','hayetah em Gn 1:2 (aula 3).'),
 'H8414': ('tohu','sem forma; vazio; deserto/lugar sem habitação; não necessariamente devastação','Aula 3.'),
 'H922': ('bohu','vazio','Aula 3; sempre junto de tohu em Gn 1:2 e Jr 4:23.'),
 'H8415': ('tehom','abismo; águas profundas','Aula 5: possível semelhança fonética com Tiamat, contestada.'),
 'H3117': ('yom','dia','Com ordinal, dia literal de 24h segundo a aula 3.'),
 'H7307': ('ruach','espírito; vento; fôlego','"o Espírito de Deus" (Gn 1:2).'),
 'H4057': ('midbar','deserto','Exemplo gramatical do artigo (aula 2); Dt 32:10 (aula 3).'),
 'H525': ('amon','arquiteto, artífice, trabalhador especializado','Pv 8:30; citado na aula 2 a partir do Midrash Rabá.'),
 'H7676': ('shabbat','sábado','"santuário no tempo" (aula 3); sétima parte da criação (aula 5).'),
 'H7218': ('rosh','cabeça','Raiz relacionada a reshit (Strong: reshit vem "from the same as H7218").'),
 'G1078': ('genesis','origem, geração','Nome grego do livro (aula 2).'),
 'G1080': ('gennaō','gerar','Aula 2.'),
 'G1135': ('gynē','mulher','Aula 2 ("aquela que dá origem").'),
 'G3056': ('logos','palavra, verbo','Jo 1:1 (aula 2).'),
 'G746': ('archē','princípio','Jo 1:1 ἐν ἀρχῇ.'),
 'G4416': ('prōtotokos','primogênito','Cl 1:15, 18.'),
 'G3439': ('monogenēs','unigênito','Jo 1:14.'),
 'G2776': ('kephalē','cabeça','Cl 1:18.'),
}
for st,(lema,sent,notas) in LEX.items():
    n = cur.execute('UPDATE lexico SET lema=?, sentidos_pt=?, notas=? WHERE strong=?', (lema,sent,notas,st)).rowcount
    if n == 0:
        cur.execute('INSERT INTO lexico(strong,lingua,lema,sentidos_pt,notas,status_verificacao) VALUES(?,?,?,?,?,?)',(st,'hebraico',lema,sent,notas,'não encontrado no Strong importado'))

# termos de outras línguas (sem Strong)
EXTRA = [
 ('egipcio','zep tepi','"primeira ocasião" ou "tempos primordiais"; hieróglifo de cabeça humana (aula 2)','Zep-Tep-J','grafia da aula aproximada; termo egípcio não verificado em fonte primária'),
 ('sumerio','Dilmun','segundo a aula, "a região onde nasce o sol", o oriente','Dilmun','não verificado em fonte primária'),
 ('sumerio','edin / edenu','lugar paradisíaco na região de Dilmun; comparado a Éden','Edim ou Edenu','não verificado em fonte primária'),
 ('hebraico','Éden (ʿeden)', 'jardim plantado "na direção do oriente" (Gn 2:8)','Éden','ver Êden; Strong H5731'),
 ('acadiano','Enūma Eliš','"quando nas alturas"; poema babilônico da criação em sete tábuas','Enuma Elis','nome acadiano; não verificado em fonte primária'),
 ('acadiano','Tiamat','caos primitivo personificado; "dragão caótico" segundo a aula','Tiamat','não verificado em fonte primária'),
 ('sumerio/acadiano','Adapa','primeiro homem em mito mesopotâmico, criado do barro; comparado a Adão','Adapa','não verificado em fonte primária'),
 ('sumerio','Alulim','primeiro rei da Lista Real Suméria (Eridu); alguns o associam a Adão','Lulim','grafia e identificação não verificadas'),
 ('egipcio','ankh','"chave da vida" / vida, no mito egípcio (aula 5)','cruz Ankh','não verificado em fonte primária'),
 ('egipcio','Khnum','deus oleiro que molda o ser humano no torno (aulas 4 e 5)','Hunum','não verificado em fonte primária'),
]
for lg,lema,sent,leg,st in EXTRA:
    cur.execute('INSERT INTO lexico(strong,lingua,lema,sentidos_pt,status_verificacao,notas) VALUES(NULL,?,?,?,?,?)',(lg,lema,sent,st,'forma na legenda: '+leg))
r=cur.execute("select id from lexico where strong='H5731'").fetchone()
if r:
    cur.execute("DELETE FROM lexico WHERE lema LIKE 'Éden (%'" )
    cur.execute("UPDATE lexico SET lema='Éden (ʿeden)', sentidos_pt='jardim plantado na direção do oriente (Gn 2:8)', notas='Strong H5731' WHERE id=?",(r[0],))

def lid(key):
    if key.startswith(('H','G')) and key[1:].isdigit():
        r = cur.execute('select id from lexico where strong=?', (key,)).fetchone()
    else:
        r = cur.execute('select id from lexico where lema=? and strong is null', (key,)).fetchone()
        if not r: r = cur.execute('select id from lexico where lema=?', (key,)).fetchone()
    if not r: raise SystemExit('LEXICO INEXISTENTE '+key)
    return r[0]

# menções: (termo, aula, tempo, forma_legenda, explicacao, ref, status)
LM = [
 ('H7225',2,'00:05:48','reshit','be (preposição "em") + reshit ("princípio") = Bereshit, nome hebraico do livro.','Gn 1:1','verificado'),
 ('H7225',2,'00:16:00','rachit','reshit pode significar princípio, cabeça, primazia, primogênito, primeiro.','Gn 1:1','verificado'),
 ('H7225',2,'00:21:48','Reshit','"Reshit, em hebraico. Princípio. Jesus para nós."','Gn 1:1','verificado'),
 ('H9003',2,'00:05:48','be','be é a preposição "em".','Gn 1:1','verificado'),
 ('H9003',2,'00:17:11','preposição B','A preposição be tem vários significados; Paulo leria be "em Cristo" (em/por meio de/com).','Cl 1:16','verificado'),
 ('H9003',2,'00:10:09','Bareshit','Para dizer "no princípio" (com artigo) seria ba-reshit; o texto traz be-reshit, sem artigo.','Gn 1:1','verificado'),
 ('H4057',2,'00:08:57','Midbar','midbar = deserto; ha-midbar = o deserto; be-midbar = em um deserto; ba-midbar = no deserto. Exemplo para explicar o artigo.',None,'verificado'),
 ('H1254',2,'00:08:03','Bará','bara = criou.','Gn 1:1','verificado'),
 ('H430',2,'00:08:03','Elohim','Elohim = Deus.','Gn 1:1','verificado'),
 ('H853',2,'00:08:03','et','et, marca do objeto direto, antes de hashamayim.','Gn 1:1','verificado'),
 ('H8064',2,'00:08:03','ha-shamai','os céus.','Gn 1:1','verificado'),
 ('H776',2,'00:08:03','ha-aretz','a terra; "ve-et ha-aretz" = e a terra.','Gn 1:1','verificado'),
 ('G1078',2,'00:06:04','Gênesis','Em grego, o nome do livro é Gênesis, "origem"; daí genealogia.',None,'verificado'),
 ('G1135',2,'00:06:04','guine','gynē = mulher, "aquela que dá origem"; origem de "ginecologista".',None,'verificado'),
 ('G1080',2,'00:06:24','guenal','gennaō = verbo "gerar".',None,'verificado'),
 ('G3056',2,'00:21:12','logos','O Verbo (logos) é o arquiteto por meio de quem Deus criou; fez-se carne (Jo 1:14).','Jo 1:1','verificado'),
 ('H525',2,'00:11:29','Amon','"Amon é um termo hebraico para trabalhador"; no Midrash, a Torá diz ser a ferramenta/arquiteto do Santo.','Pv 8:30','verificado (H525 אָמוֹן = arquiteto/artífice)'),
 ('egipcio:zep tepi',2,'00:04:23','Zep-Tep-J','Expressão egípcia para "a primeira ocasião ou tempos primordiais", escrita com cabeça humana nos hieróglifos.',None,'não verificado em fonte primária'),
 ('H9002',1,'00:16:11','vav conjuntivo','Letra vav usada como "e" nas narrativas históricas; frequente em Gn 1 (1:8, 1:13), segundo a gramática de Gesenius.','Gn 1:8','verificado'),
 ('H559',1,'00:17:09','Vayomer Elohim','"E disse Deus"; sequência típica de narrativa histórica.','Gn 1:3','verificado'),
 ('H8435',1,'00:19:45','va\'eler toledot','"elleh toledot" = "estas são as gerações"; marca narrativa histórica; toledot de Adão até Abraão e de Abraão até Jacó.','Gn 2:4','verificado'),
 ('H428',1,'00:19:45','va\'eler','elleh = "estas".','Gn 2:4','verificado'),
 ('H3117',3,'00:08:18','yom','Quando um ordinal (primeiro, segundo...) precede yom, geralmente indica dia literal de 24 horas, segundo muitos hebraístas.',None,'verificado'),
 ('H9002',3,'00:09:15','vav','Vav = "e"; vav consecutivo/conjuntivo em narrativas; vav disjuntivo abre parêntese ou introduz algo novo.','Gn 1:2','verificado'),
 ('H9002',3,'00:10:53','vav disjuntivo','Os defensores da brecha dizem que o vav de Gn 1:2 é disjuntivo; o professor concorda que é disjuntivo, mas isso indica parêntese, não continuação cronológica.','Gn 1:2','verificado'),
 ('H559',3,'00:09:52','Vai Homer','vayomer = "e disse".',None,'verificado'),
 ('H1961',3,'00:11:09','haietá','hayetah ("era"): para a brecha, "tornou-se"; para o professor, hayah só é "tornou-se" quando há mudança óbvia de estado.','Gn 1:2','verificado'),
 ('H1961',3,'00:13:31','raiá','Mesmo verbo em Gn 2:7 (tornou-se) e Gn 29:17 (era).','Gn 29:17','verificado'),
 ('H8414',3,'00:11:42','torru, vavorru','tohu vavohu = "sem forma e vazia"; para o professor, estado sem forma e sem habitantes, não devastação.','Gn 1:2','verificado'),
 ('H922',3,'00:11:42','vavorru','bohu = vazio.','Gn 1:2','verificado'),
 ('H8414',3,'00:15:28','vatorru','Dt 32:10: terra deserta (midbar) e tohu; tohu = lugar sem habitação.','Dt 32:10','verificado'),
 ('H4057',3,'00:15:28','midbar','midbar = deserto (Dt 32:10).','Dt 32:10','verificado'),
 ('H7676',3,'00:19:01','shabat','O sábado, "um santuário no tempo", encerra a criação.','Gn 2:2','verificado'),
 ('H1254',4,'00:05:37','Bará Elohim','bara = verbo criar; o Criador é chamado Elohim em Gn 1.',None and 'Gn 1:1','verificado'),
 ('H430',4,'00:05:37','Elohim','Em Gn 1 o Criador é chamado apenas Elohim.',None,'verificado'),
 ('H559',4,'00:06:06','Vai Omer Elohim','"e disse Deus".',None,'verificado'),
 ('H3068',4,'00:06:06','Hashem Elohim ou Yahweh Elohim','A partir de Gn 2:4 o Criador é chamado YHWH Elohim ("Senhor Deus").','Gn 2:4','verificado'),
 ('H8435',4,'00:04:06','Esta é a gênese','Gn 2:4 "estas são as gerações (toledot) dos céus e da terra" — na tradução lida, "Esta é a gênese".','Gn 2:4','verificado'),
 ('egipcio:Khnum',4,'00:21:18','Hunum','Khnum cria o ser humano do pó da terra no relato egípcio específico.',None,'não verificado em fonte primária'),
 ('sumerio:Dilmun',5,'00:05:09','Dilmun','Dilmun, em sumério, "a região onde nasce o sol, a região do oriente".',None,'não verificado em fonte primária'),
 ('sumerio:edin / edenu',5,'00:05:20','Edim ou Edenu','Lugar paradisíaco em Dilmun; comparado ao Éden de Gn 2:8.','Gn 2:8','não verificado em fonte primária'),
 ('hebraico:H5731',5,'00:05:35','Éden','Éden.',  'Gn 2:8','verificado'),
 ('acadiano:Enūma Eliš',5,'00:07:03','Enuma Elis','"quando nas alturas"; nome tirado das primeiras palavras, como Bereshit.',None,'não verificado em fonte primária'),
 ('H7676',5,'00:08:13','Shabat','Na sétima parte Deus celebra a criação no sábado.','Gn 2:2','verificado'),
 ('acadiano:Tiamat',5,'00:09:22','Tiamat','Caos primitivo, figura mitológica envolta em trevas.','Gn 1:2','não verificado em fonte primária'),
 ('H8415',5,'00:09:31','Terrom','tehom = abismo; alguns veem semelhança fonética com Tiamat, muitos duvidam.','Gn 1:2','verificado'),
 ('sumerio/acadiano:Adapa',5,'00:11:09','Adapa','Adapa criado do barro; alguns especialistas veem raiz fonética comum com Adão.','Gn 2:7','não verificado em fonte primária'),
 ('sumerio:Alulim',5,'00:12:51','Lulim','Primeiro rei da Lista Real Suméria; alguns pensam ser outro nome de Adão.','Gn 5:1','não verificado em fonte primária'),
 ('egipcio:ankh',5,'00:14:07','cruz Ankh','A cruz ankh, "chave da vida eterna", com que a divindade dá o fôlego de vida.',None,'não verificado em fonte primária'),
 ('egipcio:Khnum',5,'00:13:34','Hunum','Khnum cria o ser humano numa roda de oleiro, do barro.',None,'não verificado em fonte primária'),
]
for key,a,t,fl,expl,ref,st in LM:
    if ':' in key and not key.startswith(('H','G')):
        lg,lema = key.split(':',1)
        if lema.startswith('H'):
            i = lid(lema)
        else:
            r = cur.execute('select id from lexico where lingua=? and lema=?',(lg,lema)).fetchone(); i = r[0]
    else:
        i = lid(key)
    cur.execute('INSERT INTO lexico_mencoes(lexico_id,aula_id,tempo,forma_legenda,forma_corrigida,explicacao_rodrigo,versiculo_id,status_verificacao) VALUES(?,?,?,?,?,?,?,?)',
        (i,a,t,fl,cur.execute('select lema from lexico where id=?',(i,)).fetchone()[0],expl,vid(ref) if ref else None,st))

# ---------------- correções de legenda ----------------
COR = [
 (1,'00:02:50','garítico','ugarítico','nome','Língua do final do Bronze; grafia padrão "ugarítico".'),
 (1,'00:02:50','ababilônio','babilônio (provável)','nome','Provável; pode ser "babilônio" ou "acadiano".'),
 (1,'00:07:31','Serabit el-Hadim','Serabit el-Khadim','lugar','Sítio na península do Sinai com inscrições proto-sinaíticas.'),
 (1,'00:09:32','Henry Hawlinson','Henry Rawlinson','nome','Decifrador da escrita cuneiforme.'),
 (1,'00:09:32','François Champignon','Jean-François Champollion','nome','Decifrador dos hieróglifos egípcios (1822).'),
 (1,'00:14:28','Walter Kaiser Journal','Walter C. Kaiser Jr. (provável)','nome','"Journal" provavelmente é "Junior". Provável, não confirmado.'),
 (1,'00:15:15','World Biblical Commentary','Word Biblical Commentary','obra','Série de comentários.'),
 (1,'00:15:15','Gordon Vanham','Gordon J. Wenham','nome','Autor do comentário de Gênesis na Word Biblical Commentary.'),
 (1,'00:15:15','Kieselman','Kikawada? (não verificado)','nome','Nome não identificado com segurança.'),
 (1,'00:16:11','gramática do Gesenius','Gesenius\' Hebrew Grammar','obra',None),
 (1,'00:19:45','va\'eler toledot','ve\'elleh toledot (וְאֵלֶּה תוֹלְדֹת) / elleh toledot','transliteracao','Fórmula "estas são as gerações".'),
 (1,'00:20:54','Gênesis capítulo 1, versículo 11','provavelmente "Gênesis capítulo 1" (não verificado)','referencia','Frase: "No Novo Testamento, Gênesis capítulo 1, versículo 11, é tratado como narrativa histórica".'),
 (2,'00:04:23','Zep-Tep-J','zep tepi','transliteracao','Termo egípcio.'),
 (2,'00:06:14','guine','gynē (γυνή)','transliteracao',None),
 (2,'00:06:24','guenal','gennaō (γεννάω)','transliteracao',None),
 (2,'00:08:03','ha-shamai','hashamayim (הַשָּׁמַיִם)','transliteracao',None),
 (2,'00:09:55','Bah Midbar','bammidbar (בַּמִּדְבָּר)','transliteracao',None),
 (2,'00:11:29','Amon','amon (אָמוֹן, H525)','transliteracao',None),
 (2,'00:14:10','dicionário Sais','dicionário Houaiss (provável)','nome','Provável; não confirmado.'),
 (2,'00:16:00','rachit','reshit (רֵאשִׁית, H7225)','transliteracao',None),
 (2,'00:16:36','Colossenses, capítulo 1, versículo 19','leitura de Colossenses 1:15-18','referencia','O texto lido ("imagem do Deus invisível, primogênito de toda a criação...") corresponde a Cl 1:15-18.'),
 (2,'00:19:15','primagínia','primazia (provável)','palavra_comum',None),
 (2,'00:03:29','deus Atom','deus Atum','nome','Divindade criadora egípcia.'),
 (3,'00:04:48','Schofield','Scofield (Bíblia de Referência Scofield)','nome',None),
 (3,'00:06:39','australoptecos','australopitecos','palavra_comum',None),
 (3,'00:07:47','sem fome, vazia','sem forma e vazia','palavra_comum',None),
 (3,'00:03:21','a ilha de Deus','a ira de Deus (provável)','palavra_comum','Provável.'),
 (3,'00:09:52','Vai Homer','vayomer (וַיֹּאמֶר)','transliteracao',None),
 (3,'00:10:22','Vai e erri','vayehi (וַיְהִי, "e houve") (provável)','transliteracao','Provável.'),
 (3,'00:11:09','haietá','hayetah (הָיְתָה)','transliteracao',None),
 (3,'00:11:09','elorim','Elohim','transliteracao',None),
 (3,'00:11:42','torru, vavorru','tohu vavohu (תֹהוּ וָבֹהוּ)','transliteracao',None),
 (3,'00:13:03','raiá','hayah (הָיָה)','transliteracao',None),
 (3,'00:14:47','Caio Edelite','Keil e Delitzsch (Keil-Delitzsch Commentary) (provável)','nome','Provável pelo contexto "comentário ... sobre o Antigo Testamento".'),
 (3,'00:15:28','imetsahu','yimtza\'ehu (יִמְצָאֵהוּ, "encontrou-o")','transliteracao','Dt 32:10.'),
 (3,'00:15:28','vatorru','uvtohu (וּבְתֹהוּ)','transliteracao','Dt 32:10.'),
 (3,'00:20:48','Gênesis capítulo 20, versículo 11','Êxodo 20:11','referencia','A própria fala se corrige em seguida.'),
 (3,'00:23:42','não encontra guarita','não encontra guarida','palavra_comum',None),
 (4,'00:06:06','Vai Omer Elohim','vayomer Elohim','transliteracao',None),
 (4,'00:10:22','Norman Wybray','Norman Whybray','nome','Introduction to the Pentateuch.'),
 (4,'00:10:59','JPDE','JEDP (javista, eloísta, deuteronomista, sacerdotal)','palavra_comum','Ordem usual JEDP.'),
 (4,'00:12:01','Kenneth Keaton','Kenneth A. Kitchen','nome','Egiptólogo da Universidade de Liverpool.'),
 (4,'00:12:40','hierógrafos','hieróglifos','palavra_comum',None),
 (4,'00:20:21','Gleison Asher','Gleason L. Archer','nome',None),
 (4,'00:21:18','Hunum','Khnum (Cnum)','nome',None),
 (4,'00:21:56','bedenidade','benignidade','palavra_comum',None),
 (4,'00:24:06','Enki e Nimá','Enki e Ninmah','nome','Mito sumério "Enki e Ninmah".'),
 (4,'00:24:51','descontinuando','descortinando (provável)','palavra_comum',None),
 (5,'00:05:26','Edim ou Edenu','edin / eden (sumério)','transliteracao','Grafia da aula; não verificada.'),
 (5,'00:06:51','Enuma Elis','Enuma Elish','nome',None),
 (5,'00:09:40','Terrom','tehom (תְּהוֹם)','transliteracao',None),
 (5,'00:12:51','Lulim','Alulim (provável)','nome','Primeiro rei antediluviano de Eridu na Lista Real Suméria.'),
 (5,'00:13:34','Hunum','Khnum (Cnum)','nome',None),
 (5,'00:14:47','Proteus e Atena','Prometeu e Atena (provável)','nome','Prometeu molda o homem do barro na mitologia grega. Provável.'),
 (5,'00:16:52','quingu','Kingu (Qingu)','nome',None),
 (5,'00:19:16','jardim do Ében','jardim do Éden','palavra_comum',None),
 (5,'00:22:07','asseriologista Friedrich Delitz','assiriólogo Friedrich Delitzsch','nome',None),
 (5,'00:23:12','Alu','Hallo (William W. Hallo, "The Context of Scripture") (provável)','nome','Provável.'),
 (5,'00:23:24','Gordon Verham','Gordon J. Wenham','nome',None),
]
for a,t,fl,fc,tipo,j in COR:
    st = 'provável' if ('provável' in fc or 'não verificado' in fc) else 'corrigido'
    cur.execute('INSERT INTO correcoes_legenda(aula_id,tempo,forma_legenda,forma_corrigida,tipo,justificativa,status) VALUES(?,?,?,?,?,?,?)',(a,t,fl,fc,tipo,j,st))

con.commit()
print('parte 1 ok')
for t in ['aula_versiculos','lexico_mencoes','correcoes_legenda']:
    print(t, cur.execute(f'select count(*) from {t}').fetchone())
