from rf1 import *
import tryd
s0=open(S+'/u2/rk15.py').read(); exec(s0[s0.index("h='''"):s0.index("V=[]")])
V=[];N=[]
QS=['struct Qi { u32 a, b, c, d; };','struct Pq { u32 b, c; Pq& operator=(const Pq& o) { b = o.b; c = o.c; return *this; } }; struct Qi { u32 a; Pq p; u32 d; };','struct Pq { u32 b, c; }; struct Qi { u32 a; Pq p; u32 d; };','struct Qi { u32 a, b, c, d; Qi& operator=(const Qi& o) { d = o.d; a = o.a; b = o.b; c = o.c; return *this; } };','struct Qi { u32 a, b, c, d; void set(const Qi& o) { b = o.b; c = o.c; } };','struct Ref { u32 v; Ref& operator=(const Ref& o) { v = o.v; return *this; } }; struct Qi { u32 a; Ref b, c; u32 d; };']
CP={0:['*o = *s;','o->d = s->d; o->a = s->a; o->b = s->b; o->c = s->c;'],1:['*o = *s;','o->d = s->d; o->a = s->a; o->p = s->p;','o->a = s->a; o->p = s->p; o->d = s->d;'],2:['*o = *s;','o->d = s->d; o->a = s->a; o->p = s->p;'],3:['*o = *s;'],4:['o->d = s->d; o->a = s->a; o->set(*s);','o->a = s->a; o->set(*s); o->d = s->d;'],5:['*o = *s;','o->d = s->d; o->a = s->a; o->b = s->b; o->c = s->c;']}
for qi,qs in enumerate(QS):
 for cp in CP[qi]:
  for l in ('for (u32 i = 0; i < k; i++) { if (i == mx) { k = i; break; } CP s++; o++; }','for (u32 i = 0; i < k; i++, s++, o++) { if (i == mx) { k = i; break; } CP }'):
   for o in ('Qi* o = out; ',''):
    b='u32 f(u32 x, Qi* out, u32 mx) { if (x > 31) '+TW+' Sb* b = g_b + x; u32 n = fn_00b31d50(b) + 16; void* q0 = fn_00b2e4dc(n * 16, 16); Qi* s = (Qi*)q0; u32 k = fn_00b31d7c(b, (Qi*)q0, n, 0); '+o+l.replace('CP',cp)+' fn_00b2e380(q0, n * 16); return k; }'
    if not o: b=b.replace('Qi* out','Qi* o')
    V.append(h.replace('struct Qi { u32 a, b, c, d; };',qs)+b+'\n// as ._Z1fjP2Qij 00b2e890\n'); N.append((qi,cp,l[45:],o))
r=tryd.score('00b2e890',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1800]); open(S+'/keep/qz_00b2e890.cpp','w').write(V[i])
