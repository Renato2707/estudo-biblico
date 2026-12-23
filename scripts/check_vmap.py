import glob, os, collections
import xml.etree.ElementTree as ET
os.chdir('/workspace/biblia/fontes')
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
for fn in sorted(glob.glob('morphhb/*/wlc/*.xml')):
    if 'VerseMap' in fn: continue
    root=ET.parse(fn).getroot()
    seen=collections.defaultdict(list)
    for v in root.iter(NS+'verse'):
        oid=v.get('osisID'); _,c,vv=oid.split('.'); c=int(c); vv=int(vv)
        kjv=None
        for n in v.findall(NS+'note'):
            if n.text and n.text.startswith('KJV:'): kjv=n.text[4:]
        hc,hv=c,vv
        if kjv:
            p=kjv.split('.'); c=int(p[-2]); vv=int(p[-1])
        seen[(c,vv)].append((oid,kjv))
    for k,l in seen.items():
        if len(l)>1: print(os.path.basename(fn),k,l)
