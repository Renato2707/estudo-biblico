import glob, unicodedata, collections, re, os, difflib
os.chdir('/workspace/biblia/fontes')
BOOKS={'Mat':'01','Mrk':'02','Luk':'03','Jhn':'04','Act':'05','Rom':'06','1Co':'07','2Co':'08','Gal':'09','Eph':'10','Php':'11','Col':'12','1Th':'13','2Th':'14','1Ti':'15','2Ti':'16','Tit':'17','Phm':'18','Heb':'19','Jas':'20','1Pe':'21','2Pe':'22','1Jn':'23','2Jn':'24','3Jn':'25','Jud':'26','Rev':'27'}
def norm(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)[0] in 'L')
    return s.lower().replace('ς','σ').replace('ϲ','σ')
tag=collections.defaultdict(list)
for f in ['tagnt-mat-jhn.txt','tagnt-act-rev.txt']:
    for line in open(f,encoding='utf-8'):
        p=line.split()
        if not p: continue
        m=re.match(r'^([1-3A-Z][A-Za-z]{2})\.(\d+)\.(\d+)#(\d+)',p[0])
        if not m: continue
        key=(BOOKS[m.group(1)],int(m.group(2)),int(m.group(3)))
        w=p[1].split(' (')[0]
        tag[key].append((norm(w),p))
mg=collections.defaultdict(list)
for f in sorted(glob.glob('sblgnt/*/*morphgnt.txt')):
    for line in open(f,encoding='utf-8'):
        p=line.split()
        ref=p[0]
        key=(ref[:2],int(ref[2:4]),int(ref[4:6]))
        mg[key].append(p)
matched=0; unmatched=0; un=[]
for k,ws in mg.items():
    t=tag.get(k,[])
    a=[norm(x[4]) for x in ws]; b=[x[0] for x in t]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    got=set()
    for blk in sm.get_matching_blocks():
        for i in range(blk.size): got.add(blk.a+i)
    matched+=len(got); unmatched+=len(ws)-len(got)
    for i in range(len(ws)):
        if i not in got: un.append((k,ws[i][4],ws[i][6]))
print('matched',matched,'unmatched',unmatched)
print(collections.Counter(x[2] for x in un).most_common(30))
print(un[:20])
