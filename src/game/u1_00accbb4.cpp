extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al_00accbb4 { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG_00accbb4 { u32 z[2]; Al_00accbb4* al; }; extern SG_00accbb4 sg __asm__("lbl_0141c5d8");
struct B_00accbb4 { u32 cap; u32 sz; u32 z; B_00accbb4* nx; B_00accbb4* pv; u32 dat[4]; };
struct R_00accbb4 { Al_00accbb4* al; B_00accbb4* hd; u32 tag; u32 cap; u32 used; B_00accbb4 b0;
void fr(B_00accbb4* b, B_00accbb4* p) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; }
void shrink(u32) { int n = used; if (unlikely(n == 0)) return; B_00accbb4* b = hd; while (b != 0 && n != 0) { B_00accbb4* p = b->nx; u32 u = used; if (likely(n < b->sz)) { used = u - n; b->sz -= n; n = 0; } else { u32 s = b->sz; used = u - s; n -= s; b->sz = 0; if (b != &b0) { p->pv = 0; cap -= b->cap; al->v1(b, tag, 0, 0); hd = p; } } b = p; } } };
struct E_00accbb4 { int id; u32 st; u32 z[131]; };
struct A_00accbb4 { Al_00accbb4* al; u32 tag; E_00accbb4* inl; u32 z[532]; E_00accbb4* b; u32 c; u32 n; void clear() { n = 0; if (inl != b) al->v1(b, tag, 0, 0); } E_00accbb4& operator[](u32 i) { if (!(i < n)) i = 0; return b[i]; } };
extern "C" void fn_00ae2484(void*);
extern "C" void fn_00adeb80(void*);
extern "C" void fn_00adead4(void*);
struct T_00accbb4 { void* vt; void* p[37]; u32 rw[6]; A_00accbb4 a; u8 f1; u32 z2[63]; R_00accbb4 r; u32 q[6]; };
void f_00accbb4(T_00accbb4* t, bool k) { bool o = false; void* w = t->rw; if (k) { fn_00adeb80(w); o = true; } t->f1 = 0; t->r.shrink(t->r.used); fn_00ae2484(t->q); if (o) fn_00adead4(w); }
// as ._Z10f_00accbb4P10T_00accbb4b 00accbb4
