T1=open(__import__('os').environ['S']+'/u2/rk31.py').read(); exec(T1[:T1.index("T=[('const")])
Q=['','const','volatile','const volatile']; MG={'':'','const':'K','volatile':'V','const volatile':'VK'}
def ok(a,b): return all(w in b for w in a.split())
T=[t for t in itertools.product(Q,repeat=3) if ok(t[0],t[1]) and ok(t[1],t[2]) and 'volatile' in t[2]]
for ts in T:
 for cm in ('this != &o',):
   for sq in ('const volatile',):
    x=h
    for a,b in (('SZQ',sq),('T1',ts[0]),('T2',ts[1]),('T3',ts[2]),('CMP',cm),('MUT',''),('UP',''),('STT','g.beg = off; g.end = e; g.cur = off; sm(gb());')): x=x.replace(a,b)
    V.append(x+'// as ._ZN2BsC1ER%s2Rfjj 00b2f978\n'%MG[ts[0]]); N.append(ts)
r=tryd.score('00b2f978',V,['-O3']); print([(n,x[0]) for n,x in zip(N,r)]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:900]); b=T[i]
V=[];N=[]
UPS=[('up() const { m_12 = g.beg; }','up();','mutable'),('up() const { u32 v = g.beg; m_12 = v; }','up();','mutable'),('up() const { m_12 = gb(); }','up();','mutable'),('sn(u32 v) const { m_12 = v; }','sn(gb());','mutable'),('sn(u32 v) const { m_12 = v; }','sn(g.beg);','mutable'),('sn(u32 v) const { m_12 = v; }','const Bs* k = this; k->sn(k->gb());','mutable'),('sn(u32 v) const { ((Bs*)this)->m_12 = v; }','sn(gb());',''),('sn(u32 v) volatile { m_12 = v; }','sn(gb());',''),('up() volatile { m_12 = g.beg; }','up();',''),('up() volatile { u32 v = g.beg; m_12 = v; }','up();',''),('up() const volatile { m_12 = g.beg; }','up();','mutable')]
for u,c,mu in UPS:
  for vb in ('volatile u32 beg','u32 beg'):
   for se in ('g.beg = off; g.end = e; g.cur = off; ','s1(off, e); '):
    x=h.replace('void up() const { UP }','void '+u).replace('volatile u32 beg',vb)
    for a,bb in (('SZQ','const volatile'),('T1',b[0]),('T2',b[1]),('T3',b[2]),('CMP','this != &o'),('MUT',mu),('STT',se+c)): x=x.replace(a,bb)
    V.append(x+'// as ._ZN2BsC1ER%s2Rfjj 00b2f978\n'%MG[b[0]]); N.append((u,c,vb,se))
r=tryd.score('00b2f978',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:900]); open(S+'/u2/f978_b.cpp','w').write(V[i])
