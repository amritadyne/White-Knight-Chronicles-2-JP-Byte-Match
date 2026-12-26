from pm3 import *
import pm3
F.clear()
a='00acaa14'
i=pm3.H4.index('struct M {'); HB=pm3.H4[:i]
if 'void stub_any' not in HB: HB+='extern "C" void stub_any();\n'
h=HB+'''struct M { u64 z[5]; }; struct N { N* nx; int n, mx, er; };
struct L { u8 z[96]; M m; };
struct Q; typedef int (*Cb)(void*, Q*, u8, void*);
struct Q { u32 z[5]; Cb cb; void* cx; u32 z1[10]; u32 e68; u32 z2[20]; volatile u32 st; L* l; u32 z3[13]; u32 e212; N* volatile hd; };
extern "C" { void fn_00adfe40(M*); void fn_00adfd88(M*); static __attribute__((noinline)) void fn_00aca0c8(M** a, u32* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00adeb80(M*); void fn_00adead4(M*); void fn_00adfc28(u32); }
static inline void lws() { __asm__ volatile("lwsync" : : : "memory"); }
static inline void iss() { __asm__ volatile("isync" : : : "memory"); }
static inline u32 xc(volatile u32* p, u32 v) { @X }
static inline bool wk(Q* q) { N* n = q->hd; q->hd = 0; bool r = false; @W return r; }
static inline void sg(Q* q) { M* m = 0; u32 c = 0; fn_00aca0c8(&m, &c); M* k = m; fn_00adfe40(k); @S fn_00adfd88(k); }
void f(Q* q, @A st, void* v) { M* m = &q->l->m; fn_00adeb80(m); Cb cb = q->cb; void* cx = q->cx; @C fn_00adead4(m); @R }
'''
o5=dict(
 X=['u32 o = *p; iss(); lws(); *p = v; return o;','u32 o = ld(p); lws(); *p = v; return o;'],
 W=['while (n) { u32 e = q->e212; if (e == 0) e = q->e68; if (e != 0) n->er = e; N* x = n; if (++x->n == x->mx) r = true; n = x->nx; }','while (n) { u32 e = q->e212; if (e != 0 || (e = q->e68) != 0) n->er = e; n->n++; if (n->mx == n->n) { n = n->nx; r = true; } else n = n->nx; }','while (n) { int e = q->e212; if (e != 0 || (e = q->e68) != 0) n->er = e; if (n->mx == ++n->n) r = true; n = n->nx; }','for (; n; n = n->nx) { int e = q->e212; if (e == 0) e = q->e68; if (e) n->er = e; n->n++; if (n->mx == n->n) r = true; }','for (; n; n = n->nx) { int e = q->e212 ? q->e212 : q->e68; if (e) n->er = e; n->n++; if (n->mx == n->n) r = true; }'],
 S=['if (wk(q)) fn_00adfc28(c);','bool b = wk(q); if (b) fn_00adfc28(c);'],
 A=['u8','int','u32','bool'],
 C=['if ((u8)st == 1) { xc(&q->st, (u8)st); sg(q); }','if (likely((u8)st != 1)) ; else { xc(&q->st, (u8)st); sg(q); }','if ((u8)st == 1) { xc(&q->st, 1); sg(q); }','u8 s = st; if (s == 1) { xc(&q->st, s); sg(q); }'],
 R=['if (cb) return cb(cx, q, st, v); return 0;','int r = 0; if (cb) r = cb(cx, q, st, v); return r;','return cb ? cb(cx, q, st, v) : 0;'])
def g5(c):
    s=h.replace('void f(Q*','int f(Q*')
    for k in o5: s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o5,g5,70)
