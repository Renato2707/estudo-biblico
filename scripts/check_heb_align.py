import glob, collections, re, os
import xml.etree.ElementTree as ET
os.chdir('/workspace/biblia/fontes')
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
tah=collections.defaultdict(list)
for line in open('tahot-gen-deu.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    m=re.match(r'^(\w+)\.(\d+)\.(\d+)#(\d+)',p[0])
    if not m: continue
    tah[(m.group(1),int(m.group(2)),int(m.group(3)))].append(p)
print(len(tah), list(tah)[:3])
t=ET.parse(glob.glob('morphhb/*/wlc/Gen.xml')[0])
same=0;diff=[]
for v in t.getroot().iter(NS+'verse'):
    b,c,vv=v.get('osisID').split('.')
    ws=v.findall(NS+'w')
    tt=tah.get((b,int(c),int(vv)),[])
    strip=lambda s: s.replace('/','').replace('\u05be','')
    if len(ws)==len(tt) and all(strip(w.text)==strip(x[1].split('\\')[0]) for w,x in zip(ws,tt)): same+=1
    else: diff.append((v.get('osisID'),len(ws),len(tt)))
print(same,len(diff),diff[:20])
