extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al_00ace47c { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG_00ace47c { u32 z[2]; Al_00ace47c* al; }; extern SG_00ace47c sg __asm__("lbl_0141c5d8");
struct B_00ace47c { u32 cap; u32 sz; u32 z; B_00ace47c* nx; B_00ace47c* pv; };
struct R_00ace47c { Al_00ace47c* al; B_00ace47c* hd; u32 tag; u32 cap; u32 used; B_00ace47c b0;
void shrink(u32 n) { if (unlikely(n == 0)) return; B_00ace47c* b = hd; while (b != 0 && n != 0) { B_00ace47c* p = b->nx; if (likely(b->sz > n)) { used -= n; b->sz -= n; n = 0; } else { used -= b->sz; n -= b->sz; b->sz = 0; if (b != &b0) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; } } b = p; } } };
struct E_00ace47c { int id; u32 st; u32 z[131]; };
struct A_00ace47c { Al_00ace47c* al; u32 tag; E_00ace47c* inl; u32 z[532]; E_00ace47c* b; u32 c; u32 n; void clear() { n = 0; if (inl != b) al->v1(b, tag, 0, 0); } E_00ace47c& operator[](u32 i) { if (!(i < n)) i = 0; return b[i]; } };
struct T_00ace47c { void* vt; void* p[37]; u32 rw[6]; A_00ace47c a; u32 z1[44]; u8 f1; u32 z2[63]; R_00ace47c r; u32 q[6]; };
extern "C" void fn_00adeb80(void*);
extern "C" void fn_00adead4(void*);
extern "C" { static __attribute__((noinline)) int stub_fn_00acaedc(T_00ace47c* a0, s64 a1) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) void stub_fn_00accbb4(T_00ace47c* a0, int a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
int f_00ace47c(T_00ace47c* t, int id, bool en) { fn_00adeb80(t->rw); int r = 0x80010706; int i = stub_fn_00acaedc(t, id); if (likely(i >= 0)) { stub_fn_00accbb4(t, 0); E_00ace47c& e = t->a[i]; if (en) e.st &= ~1; else e.st |= 1; r = 0; } fn_00adead4(t->rw); return r; }
// as ._Z10f_00ace47cP10T_00ace47cib 00ace47c
