T1=open(__import__('os').environ['S']+'/u2/rk31.py').read(); exec(T1[:T1.index("T=[('const")])
SETS=['beg = b; end = e; cur = b;','beg = b; cur = b; end = e;','cur = b; beg = b; end = e;','end = e; beg = b; cur = b;','beg = b; end = e; cur = beg;']
for st in SETS:
 for vb in ('volatile u32 beg','u32 beg'):
  for base in (0,1):
   for stt in ('G.set(off, e); m_12 = G.beg;','G.set(off, e); m_12 = G.gb();','G.set(off, e); sm(G.beg);','m_12 = G.set2(off, e);','G.set(off, e); w1();'):
    for sg in ('off','b'):
     if sg=='b': continue
     x=h.replace('volatile u32 beg',vb).replace('u32 end; };','u32 end; void set(u32 b, u32 e) { %s } u32 set2(u32 b, u32 e) { %s return beg; } u32 gb() const { return beg; } };'%(st,st)).replace('u32 gb() const { return g.beg; } ','').replace('void s1(u32 b, u32 e) { g.beg = b; g.end = e; g.cur = b; }','void w1() { m_12 = G.beg; }')
     if base: x=x.replace('struct Bs { Rg g;','struct Bs : Rg {')
     for a,b in (('SZQ','const volatile'),('T1',''),('T2',''),('T3','volatile'),('CMP','this != &o'),('MUT',''),('UP',''),('STT',stt)): x=x.replace(a,b)
     x=x.replace('G.','' if base else 'g.')
     V.append(x+'// as ._ZN2BsC1ER2Rfjj 00b2f978\n'); N.append((st,vb,base,stt))
r=tryd.score('00b2f978',V,['-O3']); print([x[0] for x in r]); 
for i in sorted(range(len(V)),key=lambda i:r[i][0])[:2]: print(N[i],r[i][0],'; '.join(r[i][1])[:900])
open(S+'/u2/f978_b.cpp','w').write(V[i])
