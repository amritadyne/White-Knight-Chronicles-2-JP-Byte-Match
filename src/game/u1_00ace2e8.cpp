extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al_00ace2e8 { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG_00ace2e8 { u32 z[2]; Al_00ace2e8* al; }; extern SG_00ace2e8 sg __asm__("lbl_0141c5d8");
struct B_00ace2e8 { u32 cap; u32 sz; u32 z; B_00ace2e8* nx; B_00ace2e8* pv; };
struct R_00ace2e8 { Al_00ace2e8* al; B_00ace2e8* hd; u32 tag; u32 cap; u32 used; B_00ace2e8 b0;
void shrink(u32 n) { if (unlikely(n == 0)) return; B_00ace2e8* b = hd; while (b != 0 && n != 0) { B_00ace2e8* p = b->nx; if (likely(b->sz > n)) { used -= n; b->sz -= n; n = 0; } else { used -= b->sz; n -= b->sz; b->sz = 0; if (b != &b0) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; } } b = p; } } };
static inline bool lt(const int& a, const int& b) { return a < b; }
static inline bool le(int a, int b) { return a <= b; }
static inline bool gt(int a, int b) { return a > b; }
static inline int mn(int a, int b) { return a < b ? a : b; }
struct E_00ace2e8 { int id; u32 st; u32 z[131]; };
struct A_00ace2e8 { Al_00ace2e8* al; u32 tag; E_00ace2e8* inl; u32 z[532]; E_00ace2e8* b; u32 c; u32 n; void clear() { n = 0; if (inl != b) al->v1(b, tag, 0, 0); } void mv(u32 i, u32 j); E_00ace2e8& operator[](u32 i) { if (!(i < n)) i = 0; return b[i]; } };
struct T_00ace2e8 { void* vt; void* p[37]; u32 rw[6]; A_00ace2e8 a; u8 f1; u32 z2[63]; R_00ace2e8 r; u32 q[6]; };
extern "C" void fn_00adeb80(void*);
extern "C" void fn_00adead4(void*);
extern "C" { static __attribute__((noinline)) int stub_fn_00acaedc(T_00ace2e8* a0, s64 a1) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" { static __attribute__((noinline)) void stub_fn_00accbb4(T_00ace2e8* a0, int a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
extern "C" void fn_00bc8580(void*, const void*, u32);
inline void A_00ace2e8::mv(u32 i, u32 j) { if (j == i) return; int d = i < j ? 1 : -1; E_00ace2e8* p; E_00ace2e8* q = b + j; p = b + i; E_00ace2e8 x = *p; for (; (u32)p != (u32)q; p += d) *p = p[d]; *q = x; }
int f_00ace2e8(T_00ace2e8* t, int id, int to) { fn_00adeb80(t->rw); int r = 0x80010706; int i = stub_fn_00acaedc(t, id); if (likely(i >= 0)) { to = to < 0 ? 0 : to; A_00ace2e8& a = t->a; to = lt(to, a.n) ? to : a.n - 1; r = 0; if (i != to) { a.mv(i, to); r = 0; stub_fn_00accbb4(t, 0); } } fn_00adead4(t->rw); return r; }
// as ._Z10f_00ace2e8P10T_00ace2e8ii 00ace2e8
