from rf1 import *
import tryd,itertools
s0=open(S+'/u2/rk16.py').read(); exec(s0[s0.index("s0=open"):s0.index("QS=")]); 
V=[];N=[]
RF=['struct Ref { u32 v; Ref& operator=(const Ref& o) { v = o.v; return *this; } };','struct Ref { u32 v; void operator=(const Ref& o) { v = o.v; } };','struct Ref { u32 v; };','struct Ref { u32 v; Ref& operator=(const Ref& o) { if (this != &o) v = o.v; return *this; } };']
for rf in RF:
 for ty in itertools.product((0,1),repeat=4):
  q='struct Qi { '+' '.join('%s %s;'%(('u32','Ref')[t],x) for t,x in zip(ty,'abcd'))+' };'
  for cp in ('*o = *s;','o->a = s->a; o->b = s->b; o->c = s->c; o->d = s->d;','o->d = s->d; o->a = s->a; o->b = s->b; o->c = s->c;'):
   b='u32 f(u32 x, Qi* out, int mx) { if (x > 31) '+TW+' Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); Qi* s = (Qi*)q0; Qi* o = out; for (int i = 0; i < k; i++) { if (i == mx) { k = i; break; } '+cp+' s++; o++; } fn_00b2e380(q0, n * 16); return k; }'
   V.append(h.replace('struct Qi { u32 a, b, c, d; };',rf+' '+q)+b+'\n// as ._Z1fjP2Qii 00b2e890\n'); N.append((rf,ty,cp))
r=tryd.score('00b2e890',V,['-O3']); print(sorted([x[0] for x in r])[:20]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2e890.cpp','w').write(V[i])
