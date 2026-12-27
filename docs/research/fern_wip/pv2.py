import pv1
from pv1 import *
B=dict((k,v[:]) for k,v in F.items()); F.clear()
a='00aca6b4'
h=B[a][0]; h=h[:h.index('int f(Op* x')]
h+='static inline int wt(Op* const& x, s64 t) { return fn_00aca4e8(1, (Op**)&x, t); }\nstatic inline void cl(Op* x) { fn_00ad536c(x->t, x); }\nstatic inline void sy(const Op* x) { (void)x->st; __isync(); }\nstatic inline void gt(s64* o, const Op* x) { if (o) *o = x->v; }\nstatic inline void gu(Op* x, s64* o) { ld(&x->st); if (o) *o = x->v; }\nstatic inline bool dn(Op* x) { return ld(&x->st) != 0; }\nstatic inline int w0(Op* x) { if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x); return fn_00aca4e8(1, &x, 0); }\nstatic inline int wx(Op* x, s64* o) { fn_00c5eb70(x); int r = fn_00aca4e8(1, &x, 0); ld(&x->st); if (o) *o = x->v; return r; }\n'
for p in ('if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x);',):
  for w in ('Op* q = x; int r = fn_00aca4e8(1, &q, 0);','int r = wt(x, 0);','int r = fn_00aca4e8(1, &x, 0);','Op* y = x; int r = w1(y, 0);','int r = w1(x, 0);'):
    for l in ('ld(&x->st); if (o) *o = x->v;','sy(x); gt(o, x);','gu(x, o);','dn(x); gt(o, x);','ld(&x->st); gt(o, x);','ld(&q->st); if (o) *o = q->v;'):
      for c in ('fn_00ad536c(x->t, x);','cl(x);','T* t = x->t; fn_00ad536c(t, x);','fn_00ad536c(q->t, x);','fn_00ad536c(q->t, q);'):
        if 'q' in l+c and 'Op* q' not in w: continue
        add(a,h+'int f(Op* x, s64* o) { '+' '.join((p,w,l,c))+' return r; }')
add(a,h+'int f(Op* x, s64* o) { if (unlikely(x == 0)) return 0x8001070a; int r = wx(x, o); cl(x); return r; }')
add(a,h+'int f(Op* x, s64* o) { if (unlikely(x == 0)) return 0x8001070a; int r = wx(x, o); fn_00ad536c(x->t, x); return r; }')
a='00ac8030'
h=B[a][0]; h=h[:h.index('void f()')]
h+='static inline M* mk() { M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock"); return m; }\nstatic inline void dl(M* m) { if (m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }\nstruct Sp { M* p; Sp(M* m) : p(m) {} ~Sp() { dl(p); } M* rl() { M* r = p; p = 0; return r; } };\nstatic inline bool pt(M* m) { return t7(&g, m); }\nstatic inline bool tg() { return ld((volatile u32*)&g) != 0; }\n'
for n in ('M* m = mk();','M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock");','void* m = fn_00ab6da8(40, 0x10420000, 3); fn_00adf308((M*)m, "s_mediaListLock");','u32 m = (u32)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308((M*)m, "s_mediaListLock");'):
  for c in ('if (!t7(&g, (M*)m)) dl((M*)m);','if (!pt((M*)m)) dl((M*)m);','bool k = t7(&g, (M*)m); if (!k) dl((M*)m);','if (t7(&g, (M*)m)) return; dl((M*)m);','if (t7(&g, (M*)m)) return; if (m) { fn_00adfefc((M*)m); fn_00ab6ca0((void*)m, 0x10420000, 3); }','M* k = (M*)m; if (t7(&g, (M*)m)) k = 0; dl(k);','M* o = (M*)m; if (!t7(&g, (M*)m)) dl(o);','if (t3(&g, (M*)m)) dl((M*)m);','if (t2(&g, (M*)m)) dl((M*)m);','if (cas((volatile u32*)&g, 0, (u32)m)) return; dl((M*)m);'):
    for q in ('if (ld((volatile u32*)&g)) return;','if (tg()) return;'): add(a,h+'void f() { '+' '.join((q,n,c))+' }')
if __name__=='__main__': run(900)
