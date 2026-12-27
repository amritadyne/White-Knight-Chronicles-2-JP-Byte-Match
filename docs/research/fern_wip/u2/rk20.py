from rf1 import *
import tryd,itertools
s0=open(S+'/u2/rk16.py').read(); exec(s0[s0.index("s0=open"):s0.index("QS=")]); 
V=[];N=[]
Q='struct Qi { u32 a, b, c, d; '+' '.join('void s%s(u32 v) { %s = v; } u32 g%s() const { return %s; }'%(x,x,x,x) for x in 'abcd')+' };'
for od in ('dabc','abcd'):
 for st in itertools.product((0,1),repeat=4):
  for ld in ((0,0,0,0),(1,1,1,1),(0,1,1,0),(1,0,0,1),(0,1,1,1),(1,0,0,0)):
   c=''
   for x in od:
     i='abcd'.index(x); e='s->g%s()'%x if ld[i] else 's->%s'%x
     c+=('o->s%s(%s); '%(x,e) if st[i] else 'o->%s = %s; '%(x,e))
   b='u32 f(u32 x, Qi* out, int mx) { if (x > 31) '+TW+' Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); Qi* s = (Qi*)q0; Qi* o = out; for (int i = 0; i < k; i++) { if (i == mx) { k = i; break; } '+c+'s++; o++; } fn_00b2e380(q0, n * 16); return k; }'
   V.append(h.replace('struct Qi { u32 a, b, c, d; };',Q)+b+'\n// as ._Z1fjP2Qii 00b2e890\n'); N.append((od,st,ld))
r=tryd.score('00b2e890',V,['-O3']); print(sorted([x[0] for x in r])[:20]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2e890.cpp','w').write(V[i])
