import sqlite3, sys, unicodedata
con=sqlite3.connect('/workspace/biblia/biblia_estudo.sqlite')
def n(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if not unicodedata.combining(c))
aula=int(sys.argv[1]); terms=sys.argv[2:]
rows=con.execute("select inicio,texto from segmentos where aula_id=? order by ordem",(aula,)).fetchall()
for t in terms:
    hits=[r[0][:8] for r in rows if n(t) in n(r[1])]
    print(repr(t), hits[:6])
