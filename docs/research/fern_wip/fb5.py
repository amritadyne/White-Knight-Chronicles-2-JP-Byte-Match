from fb4 import *
def df(O): return ' '.join('%d-%d'%(g[1],g[2]) for g in difflib.SequenceMatcher(None,T_(),O,False).get_opcodes() if g[0]!='equal')
J=[(c1(X[x],X[y]).replace('@@',PD*n).replace(I0,I2[i]),'%d%s,%s,%s'%(n,i,x,y)) for n in range(5) for i in I2 for x in ('0','r') for y in X]
def one(j):
  O=O_(j[0]); return (df(O) if O else 'x',j[1])
with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
d=defaultdict(list)
for a,k in R: d[a].append(k)
for a in sorted(d,key=len)[:16]: print(a,'|',len(d[a]),d[a][:6])
