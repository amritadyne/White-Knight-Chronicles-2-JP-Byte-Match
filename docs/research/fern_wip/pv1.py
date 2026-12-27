import pl2,pk8,pm3,pm6,itertools
from pl2 import *
import pclimb
F.clear(); H0=pm3.H4[:pm3.H4.index('struct M {')]
# 00ac8030
a='00ac8030'
h=H0+'''struct M { u64 z[5]; }; struct G_ { M* volatile m; }; typedef M* volatile VP;
@G
extern "C" { void* fn_00ab6da8(u32, u32, int); void fn_00adf308(M*, const char*); void fn_00adfefc(M*); void fn_00ab6ca0(void*, u32, int); }
static inline bool t7(VP* p, M* n) { return cas((volatile u32*)p, 0, (u32)n); }
static inline M* t2(VP* p, M* n) { return (M*)casr((volatile u32*)p, 0, (u32)n); }
static inline M* t3(VP* p, M* n) { return (M*)casi((volatile u32*)p, 0, (u32)n); }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
inline void* operator new(__SIZE_TYPE__ n, u32 t, int k) { return fn_00ab6da8(n, t, k); }
struct MM : M { MM(const char* s) { fn_00adf308(this, s); } ~MM() { fn_00adfefc(this); } };
'''
for g,r in (('VP g __asm__("lbl_0153d208");','g'),('G_ g __asm__("lbl_0153d208");','g.m')):
  for pre in ('if (ld((volatile u32*)&R)) return;','if ((M*)ld((volatile u32*)&R) != 0) return;','if (ld((volatile u32*)&R) == 0) {'):
    for n in ('M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); fn_00adf308(m, "s_mediaListLock");','M* m = (M*)fn_00ab6da8(40, 0x10420000, 3); if (m) fn_00adf308(m, "s_mediaListLock");','void* m = fn_00ab6da8(40, 0x10420000, 3); if (m) new (m) MM("s_mediaListLock");','M* m = new (0x10420000, 3) MM("s_mediaListLock");'):
      for c in ('if (!t7(&R, (M*)m) && m)','if (t2(&R, (M*)m) != 0 && m)','if (t3(&R, (M*)m) != 0 && m)','if (unlikely(!t7(&R, (M*)m)) && m)','if (!cas((volatile u32*)&R, 0, (u32)m) && m)','if (!cas((volatile u32*)&R, 0, (u32)m)) if (m)'):
        for d in ('{ fn_00adfefc((M*)m); fn_00ab6ca0(m, 0x10420000, 3); }',):
          s=h.replace('@G',g)+'void f() { '+' '.join((pre,n,c,d)).replace('R',r)+(' }' if pre.endswith('{') else '')+' }'
          add(a,s)
a='00aca6b4'
h=H0+'''struct T; struct Op { u32 z[38]; volatile u32 st; T* t; u32 z2[4]; s64 v; };
extern "C" bool fn_00c5eb70(Op*); extern "C" void fn_00ad536c(T*, Op*);
extern "C" { static __attribute__((noinline)) int fn_00aca4e8(u32 a0, Op** a1, s64 a2) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); stub_any(); return r; } }
static inline int w1(Op* x, s64 t) { return fn_00aca4e8(1, &x, t); }
'''
if 'void stub_any' not in h: h='extern "C" void stub_any();\n'+h
for p in ('if (unlikely(x == 0)) return 0x8001070a; fn_00c5eb70(x);','int r = 0x8001070a; if (likely(x != 0)) { fn_00c5eb70(x);','if (likely(x != 0)) { fn_00c5eb70(x);'):
  for w in ('Op* q = x; int r = fn_00aca4e8(1, &q, 0);','int r = w1(x, 0);','int r; { Op* q = x; r = fn_00aca4e8(1, &q, 0); }','Op* q[1]; q[0] = x; int r = fn_00aca4e8(1, q, 0);','Op* q[1] = { x }; int r = fn_00aca4e8(1, q, 0);'):
    for l in ('ld(&x->st);','u32 s = ld(&x->st);','x->st; __isync();'):
      for o in ('if (o) *o = x->v; fn_00ad536c(x->t, x);','if (o != 0) { *o = x->v; } T* t = x->t; fn_00ad536c(t, x);'):
        if p.startswith('int r'): add(a,h+'int f(Op* x, s64* o) { '+' '.join((p,w.replace('int r =','r =').replace('int r;',''),l,o))+' } return r; }')
        elif p.endswith('{') is False and 'likely(x !=' in p: add(a,h+'int f(Op* x, s64* o) { '+' '.join((p,w,l,o))+' return r; } return 0x8001070a; }')
        else: add(a,h+'int f(Op* x, s64* o) { '+' '.join((p,w,l,o))+' return r; }')
a='00ac999c'
h=H0+'''struct M { u64 z[5]; }; struct T { u32 z[4]; M m; T* nx; void* d; u32 z4; void* p; };
extern "C" { bool fn_00c5eb48(T*); void fn_00adfe40(M*); void fn_00adfd88(M*); }
struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };
struct Lr { M& m; Lr(M& a) : m(a) { fn_00adfe40(&m); } ~Lr() { fn_00adfd88(&m); } };
'''
for l,u in (('Lk l(&t->m);',''),('Lr l(t->m);',''),('M* m = &t->m; fn_00adfe40(m);','fn_00adfd88(m);'),('fn_00adfe40(&t->m);','fn_00adfd88(&t->m);')):
  for c in ('if (t->p == 0 || v == 0) t->p = v;','if (t->p && v) ; else t->p = v;','if (!(t->p && v)) t->p = v;','if (t->p && v) return; t->p = v;','if (t->p == 0) t->p = v; else if (v == 0) t->p = v;','if (v == 0 || t->p == 0) t->p = v;','if (t->p != 0 && v != 0) { U return; } t->p = v;','if (t->p == 0 || v == 0) { t->p = v; U return; }','if (!t->p || !v) { t->p = v; }'):
    if 'return' in c and u and 'U' not in c: c=c.replace('return','{ U return; }')
    add(a,h+'void f(T* t, void* v) { fn_00c5eb48(t); '+l+' '+c.replace('U',u)+' '+u+' }')
if __name__=='__main__': run(1200)
