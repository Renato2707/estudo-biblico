#!/usr/bin/env python3
"""Importa textos bíblicos (EPUB, WLC/OSHB, SBLGNT/MorphGNT, STEPBible) para o banco."""
import glob, re, os, sqlite3, json, unicodedata, difflib, collections
import xml.etree.ElementTree as ET

BASE='/workspace/biblia'; F=BASE+'/fontes'; DB=BASE+'/biblia_estudo.sqlite'
os.chdir(F)
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'

BOOKS=[
 # ordem, osis, abrev, nome_pt, nome_original, translit, test, lingua, autor
 (1,'Gen','Gn','Gênesis','בְּרֵאשִׁית','Bereshit','AT','hebraico','Moisés (tradição)'),
 (2,'Exod','Êx','Êxodo','שְׁמוֹת','Shemot','AT','hebraico','Moisés (tradição)'),
 (3,'Lev','Lv','Levítico','וַיִּקְרָא','Wayiqra','AT','hebraico','Moisés (tradição)'),
 (4,'Num','Nm','Números','בְּמִדְבַּר','Bemidbar','AT','hebraico','Moisés (tradição)'),
 (5,'Deut','Dt','Deuteronômio','דְּבָרִים','Devarim','AT','hebraico','Moisés (tradição)'),
 (6,'Josh','Js','Josué',None,None,'AT','hebraico','Josué (tradição)'),
 (7,'Judg','Jz','Juízes',None,None,'AT','hebraico','Samuel (tradição judaica)'),
 (8,'Ruth','Rt','Rute',None,None,'AT','hebraico','Samuel (tradição judaica)'),
 (9,'1Sam','1Sm','1 Samuel',None,None,'AT','hebraico','Samuel, Natã e Gade (tradição judaica)'),
 (10,'2Sam','2Sm','2 Samuel',None,None,'AT','hebraico','Gade e Natã (tradição judaica)'),
 (11,'1Kgs','1Rs','1 Reis',None,None,'AT','hebraico','Jeremias (tradição judaica)'),
 (12,'2Kgs','2Rs','2 Reis',None,None,'AT','hebraico','Jeremias (tradição judaica)'),
 (13,'1Chr','1Cr','1 Crônicas',None,None,'AT','hebraico','Esdras (tradição judaica)'),
 (14,'2Chr','2Cr','2 Crônicas',None,None,'AT','hebraico','Esdras (tradição judaica)'),
 (15,'Ezra','Ed','Esdras',None,None,'AT','hebraico/aramaico','Esdras (tradição)'),
 (16,'Neh','Ne','Neemias',None,None,'AT','hebraico','Esdras/Neemias (tradição)'),
 (17,'Esth','Et','Ester',None,None,'AT','hebraico','incerto (tradição: Mordecai/homens da Grande Sinagoga)'),
 (18,'Job','Jó','Jó',None,None,'AT','hebraico','incerto (tradição judaica: Moisés)'),
 (19,'Ps','Sl','Salmos','תְּהִלִּים','Tehillim','AT','hebraico','Davi e outros'),
 (20,'Prov','Pv','Provérbios',None,None,'AT','hebraico','Salomão e outros'),
 (21,'Eccl','Ec','Eclesiastes',None,None,'AT','hebraico','Salomão (tradicional)'),
 (22,'Song','Ct','Cânticos',None,None,'AT','hebraico','Salomão (tradicional)'),
 (23,'Isa','Is','Isaías',None,None,'AT','hebraico','Isaías'),
 (24,'Jer','Jr','Jeremias',None,None,'AT','hebraico','Jeremias'),
 (25,'Lam','Lm','Lamentações',None,None,'AT','hebraico','Jeremias (tradição)'),
 (26,'Ezek','Ez','Ezequiel',None,None,'AT','hebraico','Ezequiel'),
 (27,'Dan','Dn','Daniel',None,None,'AT','hebraico/aramaico','Daniel'),
 (28,'Hos','Os','Oséias',None,None,'AT','hebraico','Oséias'),
 (29,'Joel','Jl','Joel',None,None,'AT','hebraico','Joel'),
 (30,'Amos','Am','Amós',None,None,'AT','hebraico','Amós'),
 (31,'Obad','Ob','Obadias',None,None,'AT','hebraico','Obadias'),
 (32,'Jonah','Jn','Jonas',None,None,'AT','hebraico','Jonas'),
 (33,'Mic','Mq','Miquéias',None,None,'AT','hebraico','Miquéias'),
 (34,'Nah','Na','Naum',None,None,'AT','hebraico','Naum'),
 (35,'Hab','Hc','Habacuque',None,None,'AT','hebraico','Habacuque'),
 (36,'Zeph','Sf','Sofonias',None,None,'AT','hebraico','Sofonias'),
 (37,'Hag','Ag','Ageu',None,None,'AT','hebraico','Ageu'),
 (38,'Zech','Zc','Zacarias',None,None,'AT','hebraico','Zacarias'),
 (39,'Mal','Ml','Malaquias',None,None,'AT','hebraico','Malaquias'),
 (40,'Matt','Mt','Mateus',None,None,'NT','grego','Mateus'),
 (41,'Mark','Mc','Marcos',None,None,'NT','grego','Marcos'),
 (42,'Luke','Lc','Lucas',None,None,'NT','grego','Lucas'),
 (43,'John','Jo','João','ΚΑΤΑ ΙΩΑΝΝΗΝ',None,'NT','grego','João'),
 (44,'Acts','At','Atos',None,None,'NT','grego','Lucas'),
 (45,'Rom','Rm','Romanos',None,None,'NT','grego','Paulo'),
 (46,'1Cor','1Co','1 Coríntios',None,None,'NT','grego','Paulo'),
 (47,'2Cor','2Co','2 Coríntios',None,None,'NT','grego','Paulo'),
 (48,'Gal','Gl','Gálatas',None,None,'NT','grego','Paulo'),
 (49,'Eph','Ef','Efésios',None,None,'NT','grego','Paulo'),
 (50,'Phil','Fp','Filipenses',None,None,'NT','grego','Paulo'),
 (51,'Col','Cl','Colossenses',None,None,'NT','grego','Paulo'),
 (52,'1Thess','1Ts','1 Tessalonicenses',None,None,'NT','grego','Paulo'),
 (53,'2Thess','2Ts','2 Tessalonicenses',None,None,'NT','grego','Paulo'),
 (54,'1Tim','1Tm','1 Timóteo',None,None,'NT','grego','Paulo'),
 (55,'2Tim','2Tm','2 Timóteo',None,None,'NT','grego','Paulo'),
 (56,'Titus','Tt','Tito',None,None,'NT','grego','Paulo'),
 (57,'Phlm','Fm','Filemom',None,None,'NT','grego','Paulo'),
 (58,'Heb','Hb','Hebreus',None,None,'NT','grego','tradicionalmente Paulo (incerto)'),
 (59,'Jas','Tg','Tiago',None,None,'NT','grego','Tiago'),
 (60,'1Pet','1Pe','1 Pedro',None,None,'NT','grego','Pedro'),
 (61,'2Pet','2Pe','2 Pedro',None,None,'NT','grego','Pedro'),
 (62,'1John','1Jo','1 João',None,None,'NT','grego','João'),
 (63,'2John','2Jo','2 João',None,None,'NT','grego','João'),
 (64,'3John','3Jo','3 João',None,None,'NT','grego','João'),
 (65,'Jude','Jd','Judas',None,None,'NT','grego','Judas'),
 (66,'Rev','Ap','Apocalipse',None,None,'NT','grego','João'),
]
OSIS2ORD={b[1]:b[0] for b in BOOKS}

def load_pt():
    """Lê o EPUB: um arquivo por capítulo, livros em ordem canônica; ignora títulos e referências."""
    X='{http://www.w3.org/1999/xhtml}'
    out={}; ordem=0; last=None
    for f in sorted(glob.glob('epub/Text/*.html')):
        raw=open(f,encoding='utf-8').read()
        if 'class="v"' not in raw: continue
        root=ET.fromstring(re.sub(r'<!DOCTYPE[^>]*>','',raw).replace('&nbsp;','\u00a0'))
        nome=re.sub(r'\s*\d+$','',root.find(X+'head/'+X+'title').text)
        if nome!=last: ordem+=1; last=nome
        cur=[None]
        def add(t):
            if t and cur[0]: out[cur[0]]+=t
        def walk(el):
            tg=el.tag.replace(X,''); cl=el.get('class')
            if tg in ('h1','h2','h3','h4','h5') or (tg=='p' and cl=='qa'): return
            if tg=='a' and cl=='v':
                c,v=map(int,el.get('id')[1:].split('.')); cur[0]=(ordem,c,v); out[cur[0]]=''; return
            if tg=='p' or tg=='br': add(' ')
            add(el.text)
            for ch in el: walk(ch); add(ch.tail)
        walk(root.find(X+'body'))
    assert ordem==66, ordem
    return {k:re.sub(r'\s+',' ',v).strip() for k,v in out.items()}

# ---------- transliteração simplificada do hebraico ----------
CONS={'א':'ʾ','ב':'v','ג':'g','ד':'d','ה':'h','ו':'w','ז':'z','ח':'ch','ט':'t','י':'y','כ':'kh','ך':'kh',
 'ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'s','ע':'ʿ','פ':'f','ף':'f','צ':'ts','ץ':'ts','ק':'q','ר':'r','ש':'sh','ת':'th'}
DAG={'ב':'b','כ':'k','פ':'p'}
VOW={'\u05b0':'e','\u05b1':'e','\u05b2':'a','\u05b3':'o','\u05b4':'i','\u05b5':'e','\u05b6':'e','\u05b7':'a','\u05b8':'a',
 '\u05b9':'o','\u05ba':'o','\u05bb':'u','\u05bc':'','\u05c7':'o'}
def heb_translit(word):
    res=[]; chars=list(word); i=0
    parts=word.split('/')
    outp=[]
    for part in parts:
        out=''; cs=list(part); j=0
        while j < len(cs):
            c=cs[j]
            if c in CONS or c=='ש':
                letter=c; dagesh=False; shin=None; vows=[]; j+=1
                while j < len(cs) and (unicodedata.combining(cs[j]) or cs[j] in ('\u05c1','\u05c2')):
                    m=cs[j]
                    if m=='\u05bc': dagesh=True
                    elif m=='\u05c1': shin='sh'
                    elif m=='\u05c2': shin='s'
                    elif m in VOW: vows.append(VOW[m])
                    j+=1
                if letter=='ש': lat=shin or 'sh'
                elif letter in DAG and dagesh: lat=DAG[letter]
                elif letter=='ו' and dagesh and not vows: lat='w'  # shuruq
                else: lat=CONS[letter]
                if letter=='ו' and dagesh and not vows and out.endswith(('a','e','i','o')) is False:
                    pass
                out+=lat+''.join(v for v in vows if v)
            else:
                j+=1
        outp.append(out)
    return ' '.join(outp)

GR={'α':'a','β':'b','γ':'g','δ':'d','ε':'e','ζ':'z','η':'ē','θ':'th','ι':'i','κ':'k','λ':'l','μ':'m','ν':'n','ξ':'x',
 'ο':'o','π':'p','ρ':'r','σ':'s','ς':'s','τ':'t','υ':'y','φ':'ph','χ':'ch','ψ':'ps','ω':'ō'}
def gr_translit(w):
    d=unicodedata.normalize('NFD',w.lower()); out=''; rough=False
    for c in d:
        if c=='\u0314': rough=True
    for c in d:
        if unicodedata.combining(c): continue
        out+=GR.get(c,c if c.isalpha() else '')
    if rough: out='h'+out
    out=out.replace('gg','ng').replace('gk','nk').replace('gx','nx').replace('gch','nch')
    return out

def consonantal(w):
    return ''.join(c for c in w if '\u05d0'<=c<='\u05ea' or c in '/־')

# ---------- morfologia ----------
morph_desc={}
t=ET.parse(glob.glob('morphhb/*/parsing/Oshm.xml')[0])
for e in t.getroot().iter():
    if e.tag.endswith('entryFree') and e.get('n'):
        morph_desc[e.get('n')]=' '.join(''.join(e.itertext()).split())

POS_GR={'A-':'adjetivo','C-':'conjunção','D-':'advérbio','I-':'interjeição','N-':'substantivo','P-':'preposição',
 'RA':'artigo definido','RD':'pronome demonstrativo','RI':'pronome interrogativo/indefinido','RP':'pronome pessoal',
 'RR':'pronome relativo','V-':'verbo','X-':'partícula'}
def gr_parse_desc(pos,p):
    d=[POS_GR.get(pos,pos)]
    person,tense,voice,mood,case,num,gen,deg=list(p)
    M={'1':'1ª pessoa','2':'2ª pessoa','3':'3ª pessoa'}
    T={'P':'presente','I':'imperfeito','F':'futuro','A':'aoristo','X':'perfeito','Y':'mais-que-perfeito'}
    V={'A':'voz ativa','M':'voz média','P':'voz passiva'}
    Mo={'I':'indicativo','D':'imperativo','S':'subjuntivo','O':'optativo','N':'infinitivo','P':'particípio'}
    C={'N':'nominativo','G':'genitivo','D':'dativo','A':'acusativo','V':'vocativo'}
    Nu={'S':'singular','P':'plural'}
    G={'M':'masculino','F':'feminino','N':'neutro'}
    for x,mp in ((person,M),(tense,T),(voice,V),(mood,Mo),(case,C),(num,Nu),(gen,G)):
        if x!='-': d.append(mp.get(x,x))
    return ', '.join(d)

# ---------- STEPBible ----------
def strong_base(s):
    m=re.match(r'^([HG])0*(\d+)',s or '')
    return f"{m.group(1)}{m.group(2)}" if m else None

tah=collections.defaultdict(list)
for line in open('tahot-gen-deu.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    m=re.match(r'^(\w+)\.(\d+)\.(\d+)#(\d+)',p[0])
    if m: tah[(m.group(1),int(m.group(2)),int(m.group(3)))].append(p)
TAGB={'Mat':'Matt','Mrk':'Mark','Luk':'Luke','Jhn':'John','Act':'Acts','Rom':'Rom','1Co':'1Cor','2Co':'2Cor','Gal':'Gal','Eph':'Eph','Php':'Phil','Col':'Col','1Th':'1Thess','2Th':'2Thess','1Ti':'1Tim','2Ti':'2Tim','Tit':'Titus','Phm':'Phlm','Heb':'Heb','Jas':'Jas','1Pe':'1Pet','2Pe':'2Pet','1Jn':'1John','2Jn':'2John','3Jn':'3John','Jud':'Jude','Rev':'Rev'}
tag=collections.defaultdict(list)
for fn in ['tagnt-mat-jhn.txt','tagnt-act-rev.txt']:
    for line in open(fn,encoding='utf-8'):
        p=line.rstrip('\n').split('\t')
        if not p or not p[0]: continue
        m=re.match(r'^([1-3A-Z][A-Za-z]{2})\.(\d+)\.(\d+)#(\d+)',p[0])
        if m and len(p)>4: tag[(TAGB[m.group(1)],int(m.group(2)),int(m.group(3)))].append(p)

def norm_gr(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)[0]=='L')
    return s.lower().replace('ς','σ').replace('ϲ','σ')
def norm_heb(s):
    s=s.split('\\')[0].replace('/','').replace('־','')
    return ''.join(c for c in s if '\u05d0'<=c<='\u05ea')

def align(a,b):
    """a,b listas de chaves normalizadas; devolve dict idx_a -> idx_b"""
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); got={}
    for blk in sm.get_matching_blocks():
        for i in range(blk.size): got[blk.a+i]=blk.b+i
    return got

VMAP={}
_vm=ET.parse('morphhb/morphhb-master/wlc/VerseMap.xml').getroot()
for e in _vm.iter():
    if e.tag.endswith('verse') and e.get('wlc') and e.get('kjv'):
        w=e.get('wlc').split('!'); k=e.get('kjv').split('!')
        VMAP.setdefault(w[0],[]).append((k[0], e.get('type'), w[1] if len(w)>1 else None, k[1] if len(k)>1 else None))

def main():
    if os.path.exists(DB): os.remove(DB)
    con=sqlite3.connect(DB); cur=con.cursor()
    cur.executescript(open(BASE+'/schema.sql',encoding='utf-8').read())
    for b in BOOKS:
        cur.execute('INSERT INTO livros(id,ordem,codigo_osis,abrev_pt,nome_pt,nome_original,nome_original_translit,testamento,lingua_original,autor_tradicional) VALUES(?,?,?,?,?,?,?,?,?,?)',(b[0],)+b)
    pt=load_pt()
    vid={}
    stats=collections.Counter()
    # AT
    for b in BOOKS[:39]:
        ordem,osis=b[0],b[1]
        fn=glob.glob(f'morphhb/*/wlc/{osis}.xml')[0]
        root=ET.parse(fn).getroot()
        nchap=0
        for v in root.iter(NS+'verse'):
            _,c,vv=v.get('osisID').split('.'); c=int(c); vv=int(vv)
            nchap=max(nchap,c)
            hc,hv=c,vv
            vm=VMAP.get(v.get('osisID'))
            kjv=None
            if vm:
                kjv=vm[0][0]
                p=kjv.split('.'); c=int(p[-2]); vv=int(p[-1])
            ref=f"{b[2]} {c}:{vv}"
            refh=f"{b[2]} {hc}:{hv}" if (hc,hv)!=(c,vv) else None
            # palavras
            words=[]; kq={}
            for el in list(v):
                tag_=el.tag.replace(NS,'')
                if tag_=='w':
                    words.append({'el':el,'mq':0,'kq':None})
                elif tag_=='seg' and el.get('type')=='x-maqqef' and words:
                    words[-1]['mq']=1
                elif tag_=='note' and el.get('type')=='variant' and words:
                    q=el.find('.//'+NS+'rdg/'+NS+'w')
                    if q is None:
                        q=el.find('.//'+NS+'rdg')
                    qt=''.join(q.itertext()) if q is not None else ''
                    words[-1]['kq']='ketiv: '+''.join(el.itertext() if False else [words[-1]['el'].text or '']) +'; qere: '+qt
            # alinhar TAHOT (numeração OSHB = hebraica)
            tt=tah.get((osis,hc,hv),[])
            amap=align([norm_heb(''.join(w['el'].itertext())) for w in words],[norm_heb(x[1]) for x in tt]) if tt else {}
            orig=[]; transl=[]; lang_ar=False
            rows=[]
            for i,w in enumerate(words):
                el=w['el']; txt=''.join(el.itertext())
                lemma=el.get('lemma',''); morph=el.get('morph','')
                comps=[]
                for part in lemma.split('/'):
                    part=part.strip()
                    if re.match(r'^\d',part): comps.append('H'+re.match(r'^(\d+)',part).group(1))
                    elif part: comps.append(part)  # prefixos b, c, d, l, m, k...
                mains=[x for x in comps if x.startswith('H')]
                main=mains[-1] if mains else None
                lang='aramaico' if morph.startswith('A') else 'hebraico'
                if lang=='aramaico': lang_ar=True
                tr=None; trf=None; gloss=None
                if i in amap:
                    x=tt[amap[i]]; tr=x[2]; trf='STEPBible TAHOT'; gloss=x[3]
                else:
                    tr=heb_translit(txt); trf='gerada (simplificada)'
                orig.append(txt+('־' if w['mq'] else ''))
                transl.append(tr)
                pref='/'.join(x for x in comps if not x.startswith('H')) or None
                rows.append((i+1,lang,txt,consonantal(txt),tr,trf,main,'/'.join(comps),lemma,morph,morph_desc.get(morph),gloss,None,pref,w['mq'],w['kq'],'OSHB/WLC'+(' + TAHOT' if i in amap else '')))
            lingua='aramaico' if (rows and all(r[1]=='aramaico' for r in rows)) else ('hebraico/aramaico' if lang_ar else 'hebraico')
            ex=cur.execute('SELECT id, ref_hebraica, texto_original, transliteracao FROM versiculos WHERE livro_id=? AND capitulo=? AND versiculo=?',(ordem,c,vv)).fetchone()
            if ex:
                # dois versículos hebraicos correspondem a um só versículo protestante: juntar
                v_id=ex[0]
                rh=(ex[1] or '')+'; '+f"{b[2]} {hc}:{hv}"
                cur.execute('UPDATE versiculos SET ref_hebraica=?, texto_original=?, transliteracao=? WHERE id=?',(rh.strip('; '), ex[2]+' '+ ' '.join(orig), ex[3]+' '+' '.join(transl), v_id))
                off=cur.execute('SELECT COALESCE(MAX(ordem),0) FROM palavras_ocorrencias WHERE versiculo_id=?',(v_id,)).fetchone()[0]
                rows=[(r[0]+off,)+r[1:] for r in rows]
                stats['vers_fundidos']+=1
            else:
                cur.execute('INSERT INTO versiculos(livro_id,capitulo,versiculo,ref,texto_pt,texto_original,transliteracao,lingua,ref_hebraica) VALUES(?,?,?,?,?,?,?,?,?)',
                (ordem,c,vv,ref,pt.get((ordem,c,vv)),' '.join(orig),' '.join(transl),lingua,refh))
                v_id=cur.lastrowid
            vid[(ordem,c,vv)]=v_id
            for r in rows:
                cur.execute('INSERT INTO palavras_ocorrencias(versiculo_id,ordem,lingua,escrita_original,escrita_consonantal,transliteracao,translit_fonte,strong_principal,strong_componentes,lemma,morfologia,morfologia_descricao,traducao_literal,traducao_pt,prefixos,maqqef_apos,ketiv_qere,fonte) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',(v_id,)+r)
            stats['palavras_AT']+=len(rows); stats['vers_AT']+=1
        cur.execute('UPDATE livros SET n_capitulos=? WHERE id=?',(nchap,ordem))
    # NT
    mg_files=sorted(glob.glob('sblgnt/*/*morphgnt.txt'))
    mg_by_book=collections.defaultdict(lambda: collections.defaultdict(list))
    for fn in mg_files:
        for line in open(fn,encoding='utf-8'):
            p=line.split()
            if len(p)<7: continue
            bk=int(p[0][:2])+39; c=int(p[0][2:4]); vv=int(p[0][4:6])
            mg_by_book[bk][(c,vv)].append(p)
    for b in BOOKS[39:]:
        ordem=b[0]; osis=b[1]; nchap=0
        for (c,vv),ws in sorted(mg_by_book[ordem].items()):
            nchap=max(nchap,c)
            tt=tag.get((osis,c,vv),[])
            amap=align([norm_gr(x[4]) for x in ws],[norm_gr(x[1].split(' (')[0]) for x in tt]) if tt else {}
            orig=[]; transl=[]; rows=[]
            for i,p in enumerate(ws):
                pos,parse,text,word,normw,lemma=p[1],p[2],p[3],p[4],p[5],p[6]
                st=None; tr=None; trf=None; gloss=None
                if i in amap:
                    x=tt[amap[i]]; st=strong_base(x[3].split('=')[0])
                    m=re.search(r'\(([^)]*)\)',x[1]); tr=m.group(1) if m else None; trf='STEPBible TAGNT'; gloss=x[2]
                if not tr: tr=gr_translit(word); trf='gerada (simplificada)'
                orig.append(text); transl.append(tr)
                rows.append((i+1,'grego',text,None,tr,trf,st,st,lemma,pos+' '+parse,gr_parse_desc(pos,parse),gloss,None,None,0,None,'SBLGNT/MorphGNT'+(' + TAGNT' if i in amap else '')))
            ref=f"{b[2]} {c}:{vv}"
            cur.execute('INSERT INTO versiculos(livro_id,capitulo,versiculo,ref,texto_pt,texto_original,transliteracao,lingua) VALUES(?,?,?,?,?,?,?,?)',
                (ordem,c,vv,ref,pt.get((ordem,c,vv)),' '.join(orig),' '.join(transl),'grego'))
            v_id=cur.lastrowid
            for r in rows:
                cur.execute('INSERT INTO palavras_ocorrencias(versiculo_id,ordem,lingua,escrita_original,escrita_consonantal,transliteracao,translit_fonte,strong_principal,strong_componentes,lemma,morfologia,morfologia_descricao,traducao_literal,traducao_pt,prefixos,maqqef_apos,ketiv_qere,fonte) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',(v_id,)+r)
            stats['palavras_NT']+=len(rows); stats['vers_NT']+=1
        cur.execute('UPDATE livros SET n_capitulos=? WHERE id=?',(nchap,ordem))
    for (o,c,v),txt in sorted(pt.items()):
        if not cur.execute('SELECT 1 FROM versiculos WHERE livro_id=? AND capitulo=? AND versiculo=?',(o,c,v)).fetchone():
            cur.execute('INSERT INTO versiculos(livro_id,capitulo,versiculo,ref,texto_pt) VALUES(?,?,?,?,?)',(o,c,v,f"{BOOKS[o-1][2]} {c}:{v}",txt))
            stats['somente_pt']+=1
    con.commit()
    print(dict(stats))
    for q in ["select count(*) from versiculos","select count(*) from versiculos where texto_pt is null","select count(*) from palavras_ocorrencias where strong_principal is null and lingua='grego'","select count(*) from palavras_ocorrencias where translit_fonte like 'gerada%'","select count(*) from versiculos where ref_hebraica is not null"]:
        print(q, cur.execute(q).fetchone())
    for r in cur.execute("select ref, texto_pt, texto_original, transliteracao from versiculos where ref in ('Gn 1:1','Gn 1:2','Jo 1:1','Sl 51:1','Êx 20:11')"): print(r)
    for r in cur.execute("select p.ordem,p.escrita_original,p.transliteracao,p.strong_componentes,p.morfologia,p.morfologia_descricao,p.traducao_literal from palavras_ocorrencias p join versiculos v on v.id=p.versiculo_id where v.ref in ('Gn 1:1','Jo 1:1')"): print(r)
main()
