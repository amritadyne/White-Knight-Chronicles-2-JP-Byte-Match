import sys,os
import nb7; from nb7 import *
B={k:[body(s) for l,s in v] for k,v in F.items()}
F.clear()
from mam import main
C('00b5d4d8','Pv',*[x for s in B['00b5d4d8'] for x in (s.replace('&n); u32 k = 0;','&n); u32 w = n; u32 k = 0;').replace('al(al(n)','al(al(w)'),s.replace('&n); u32 k = 0;','&n); u32 w = al(n); u32 k = 0;').replace('al(al(n)','al(w'))])
C('00b7a5e4','P1T',*[s.replace('t->w > *fn_0105ad88(72)','*fn_0105ad88(72) < t->w') for s in B['00b7a5e4']])
P=[]
for s in B['00b7bf50']:
  P.append(s.replace('u32 n) { void* r','u32 n) { char* m = mg.m; void* r').replace('mg.m','m').replace('m = m;','m = mg.m;'))
  P.append(s.replace('u32 n) { void* r = fn_00b89d40(mg.m, s, n)','u32 n) { void* r = mg.al(s, n)').replace('char m[4]; }; Mg','char m[4]; inline void* al(u32 s, u32 n); }; Mg').replace('void* f(u32','inline void* Mg::al(u32 s, u32 n) { return fn_00b89d40(m, s, n); }\nvoid* f(u32'))
  t=s.replace('void* f(u32','struct M4 { char z[4]; inline void* al(u32 s, u32 n) { return fn_00b89d40(this, s, n); } inline u32 tot() { return fn_00b896ec(this); } };\nvoid* f(u32').replace('fn_00b89d40(mg.m, s, n);','((M4*)mg.m)->al(s, n);').replace('fn_00b896ec(mg.m)','((M4*)mg.m)->tot()')
  P.append(t); P.append(t.replace('void* r =','void* r; r ='))
  P.append(s.replace('void* r = fn','void* r; void* q; q = fn').replace('n); if (!r)','n); r = q; if (!r)').replace('n); if (r)','n); r = q; if (r)'))
C('00b7bf50','jj',*P)
P=[]
for s in B['00b7c474']:
  for at in ('if (dbg) for (;;) {}','while (dbg) {}','if (!dbg) goto e; for (;;) {} e:;'):
   for v in (0,1):
    t=s.replace('if (dbg) for (;;) {}',at).replace('u32 z40; It* b; It* e; };','struct { u32 z40; It* b; It* e; } v; };')
    if v==0: t=t.replace('d->b','d->v.b').replace('d->e','d->v.e')
    else: t=t.replace('struct { u32 z40; It* b; It* e; } v;','struct Vc { u32 z40; It* b; It* e; inline It* begin() { return b; } inline It* end() { return e; } } v;').replace('d->b','d->v.begin()').replace('d->e','d->v.end()')
    P.append(t); 
    P.append(t.replace('void f(A* a, B* b, D* d) {','void f(A* a, B* b, D* d) { D::Vc& w = d->v;' if v else 'void f(A* a, B* b, D* d) {').replace('d->v.','w.' if v else 'd->v.'))
C('00b7c474','P1AP1BP1D',*dict.fromkeys(P))
P=[]
GE='struct En { u64 t, d; void* p; };\nstruct Rg { int i; En e[64]; };\nstruct Gt { char z0[672]; Rg r; char z1[%d]; Mx m; char z2[8]; u64 t0; bool on; inline void fl(XT x); };\nextern "C" int fn_00bcc1d0(const char*, ...);\nGt g __asm__("lbl_01551208");\n'%(2240-680-64*24)
for xt in ('void*','u32'):
 for ix in ('En* e = r.e + r.i; e->p = X; u64 t = tb(); u64 d = t - t0; e->d = d; e->t = t; t0 = t; r.i = (r.i + 1) % 64;','En* e = r.e + r.i; e->p = X; u64 t = tb(); u64 d = t - t0; e->t = t; e->d = d; t0 = t; r.i = (r.i + 1) % 64;','En* e = r.e + r.i; e->p = X; u64 t = tb(); u64 d = t - t0; r.i = (r.i + 1) % 64; e->t = t; e->d = d; t0 = t;','En* e = r.e + r.i; e->p = X; u64 t = tb(); u64 d = t - t0; r.i = (r.i + 1) % 64; e->d = d; e->t = t; t0 = t;'):
  for w in ('if (m.lk() != 0) return; %s m.ul();','if (m.lk() == 0) { %s m.ul(); }'):
   for fx in ('void f(void* x) { g.fl(%s); }'%('(u32)x' if xt=='u32' else 'x'),):
    P.append(SA+LX+MX.replace('u32 x[6]','u32 x[6]')+GE.replace('XT',xt)+TB2+'inline void Gt::fl(%s x) { %s }\n%s'%(xt,w%(ix.replace('X;','(void*)x;' if xt=='u32' else 'x;')+' if (on) fn_00bcc1d0("flip %llu, %lld, %d\\n", t, d, x);'),fx))
C('00b7eec4','Pv',*P)
if __name__=='__main__': main()
