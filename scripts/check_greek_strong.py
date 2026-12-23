import glob, unicodedata, collections, re, os
os.chdir('/workspace/biblia/fontes')
def norm(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return s.lower().replace('ς','σ').replace('ϲ','σ')
lem2strong=collections.defaultdict(set)
for f in ['tagnt-mat-jhn.txt','tagnt-act-rev.txt']:
    for line in open(f,encoding='utf-8'):
        p=line.rstrip('\n').split('\t')
        if not re.match(r'^[1-3A-Z][A-Za-z]{2}\.\d+\.\d+#',p[0]): continue
        if len(p)<6: continue
        d=p[4]
        if '=' in d:
            lem=d.split('=')[0]
            lem2strong[norm(lem)].add(p[3].split('=')[0])
print(len(lem2strong))
tot=0; miss=collections.Counter(); multi=collections.Counter()
for f in sorted(glob.glob('sblgnt/*/*morphgnt.txt')):
    for line in open(f,encoding='utf-8'):
        p=line.split()
        if len(p)<7: continue
        lem=p[6]; tot+=1
        s=lem2strong.get(norm(lem))
        if not s: miss[lem]+=1
        elif len(s)>1: multi[(lem,tuple(sorted(s)))]+=1
print(tot, sum(miss.values()), len(miss), sum(multi.values()))
print(miss.most_common(40))
print(multi.most_common(30))
