from pb1 import *
F.clear()
AL='struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");\n'
RG='''struct B { u32 cap; u32 sz; u32 z; B* nx; B* pv; };
struct R { Al* al; B* hd; u32 tag; u32 cap; u32 used; B b0;
void shrink(u32 n) { if (unlikely(n == 0)) return; @1 } };
struct E { int id; u32 st; u32 z[131]; };
struct A { Al* al; u32 tag; E* inl; u32 z[532]; E* b; u32 c; u32 n; void clear() { n = 0; if (inl != b) al->v1(b, tag, 0, 0); } E& operator[](u32 i) { if (!(i < n)) i = 0; return b[i]; } };
'''
SH=['B* b = hd; while (b != 0 && n != 0) { B* p = b->nx; if (likely(b->sz > n)) { used -= n; b->sz -= n; n = 0; } else { used -= b->sz; n -= b->sz; b->sz = 0; if (b != &b0) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; } } b = p; }',
 'for (B* b = hd; b != 0 && n != 0; ) { B* c = b; b = b->nx; u32 s = c->sz; if (likely(s > n)) { used -= n; c->sz -= n; n = 0; } else { used -= s; c->sz = 0; n -= s; if (c != &b0) { cap -= c->cap; b->pv = 0; al->v1(c, tag, 0, 0); hd = b; } } }',
 'B* b = hd; while (b) { if (n == 0) break; B* p = b->nx; u32 s = b->sz; if (likely(s > n)) { used -= n; b->sz -= n; n = 0; } else { used -= s; n -= s; b->sz = 0; if (&b0 != b) { p->pv = 0; cap -= b->cap; al->v1(b, tag, 0, 0); hd = p; } } b = p; }']
TT='struct T { virtual ~T(); void* p[37]; u32 rw[6]; A a; u8 f1; u32 z2[63]; R r; u32 q[6]; };\n'
def dt(a): 
    s=P+AL+RG+X(a,'void fn_00ae2514(void*)','void fn_00ae04ec(void*)')+'struct T;\n'+X(a,'void fn_00ac93f0(T*)','void fn_00ab6ca0(void*, u32, int)')+TT+'T::~T() { fn_00ae2514(q); r.shrink(r.used); a.clear(); fn_00ae04ec(rw); fn_00ac93f0(this); @2}\n// as ._ZN1TD1Ev 0\n'
    return s
for a in ('00acb8b8','00acbd88','00acecb0'): add(a,V(dt(a),[''],SH,['fn_00ab6ca0(this, 0x10000100, 3); ' if a=='00acb8b8' else '']))
TV=TT.replace('virtual ~T();','void* vt;')
a='00accbb4'; add(a,V(P+AL+RG+X(a,'void fn_00ae2484(void*)','void fn_00adeb80(void*)','void fn_00adead4(void*)')+TV+'void f(T* t, bool k) { bool o = false; if (!k) { fn_00adeb80(t->rw); o = true; } @0 t->r.shrink(t->r.used); fn_00ae2484(t->q); if (o) fn_00adead4(t->rw); }',['t->f1 = 0;'],SH))
AC='static inline E* at(T* t, int i) { return &t->a[i]; }\n'
a='00ace47c'; add(a,V(P+AL+RG+TV+X(a,'void fn_00adeb80(void*)','void fn_00adead4(void*)','int fn_00acaedc(T*, s64)','void fn_00accbb4(T*, int)')+'int f(T* t, int id, bool en) { fn_00adeb80(t->rw); int r = 0x80010706; int i = fn_00acaedc(t, id); if (likely(i >= 0)) { fn_00accbb4(t, 0); @0 r = 0; } fn_00adead4(t->rw); return r; }',['E& e = t->a[i]; if (en) e.st &= ~1; else e.st |= 1;','if (en) t->a[i].st &= ~1; else t->a[i].st |= 1;','E* e = &t->a[i]; if (!en) e->st |= 1; else e->st &= ~1;'],SH[:1]))
MV='void mv(int f, int t) { if (f != t) { @3 E x; @4 } }'
a='00ace2e8'; add(a,V(P+AL+RG.replace('E& operator[]','@0 E& operator[]')+TV+X(a,'void fn_00adeb80(void*)','void fn_00adead4(void*)','int fn_00acaedc(T*, s64)','void fn_00accbb4(T*, int)','void fn_00bc8580(void*, const void*, u32)')+'@2',['void mv(u32 i, u32 j);'],SH[:1],['inline void A::mv(u32 i, u32 j) { if (i == j) return; int d = i < j ? 1 : -1; E* p = b + i; E* q = b + j; E x; fn_00bc8580(&x, p, 532); @3 fn_00bc8580(q, &x, 532); }\nint f(T* t, int id, int to) { fn_00adeb80(t->rw); int r = 0x80010706; int i = fn_00acaedc(t, id); if (likely(i >= 0)) { if (to < 0) to = 0; int n = t->a.n; if (to >= n) to = n - 1; r = 0; if (i != to) { t->a.mv(i, to); r = 0; fn_00accbb4(t, 0); } } fn_00adead4(t->rw); return r; }']))
F[a]=[x.replace('@3',y) for x in F[a] for y in ('for (; p != q; p += d) fn_00bc8580(p, p + d, 532);','while (p != q) { E* n = p + d; fn_00bc8580(p, n, 532); p = n; }','E* n = p + d; while (p != q) { fn_00bc8580(n - d, n, 532); p = n; n += d; }','for (E* n = p + d; n - d != q; n += d) fn_00bc8580(n - d, n, 532);')]
a='00ad54e4'; add(a,V(P+AT+M+'struct Op { Op* nx; u32 z[6]; u32 fl; u32 z1[4]; volatile u32 st; u32 z2[3]; u32 a64; int er; };\nstruct T { u32 z[14]; M m; u32 z1[110]; Op* l; };\n'+X(a,'void fn_00ad493c(T*, Op*, void*)','void fn_00acaa14(Op*, int, int)','void fn_00ad536c(T*, Op*)',*LK)+'void f(T* t, Op* o) { while (o) { Op* n = o->nx; o->nx = 0; o->er = 0x80010708; o->nx = t->l; t->l = o; fn_00ad493c(t, o, &o->a64); if (!(o->fl & 0x400)) { fn_00adfd88(&t->m); @0 fn_00acaa14(o, 1, 0); if (@1) fn_00ad536c(t, o); fn_00adfe40(&t->m); } o = n; } }',['u32 w = ld(&o->st) & 0x100;','bool w = (ld(&o->st) & 0x100) != 0;'],['w']))
if __name__=='__main__': run(1000)
