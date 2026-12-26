extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct E { int id; int st; u32 c, d; int e; char p[256]; char q[256]; };
struct A { u32 z[535]; E* b; u32 q; u32 n; u32 z9; u32 size() const { return n; } E& operator[](u32 i) { if (!(i < n)) i = 0; return b[i]; } };
struct T { u32 z[38]; u32 rw[6]; A a; };
extern "C" void fn_00adecdc(void*);
extern "C" void fn_00adec30(void*);
extern "C" { static __attribute__((noinline)) int fn_00acaedc(T* a0, s64 a1) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
int f(T* t, int id, u32* o0, u32* o1, u32* o2, u32* o3, u32* o4, u32* o5) { int r = 0x80010706; fn_00adecdc(t->rw); int i = fn_00acaedc(t, id); if (likely(i >= 0)) { E& e = t->a[i]; if (o0) *o0 = i; if (o1) *o1 = (u32)e.p; if (o2) *o2 = e.c; if (o3) *o3 = e.d; if (o4) *o4 = (u32)e.q; r = 0; if (o5) *o5 = e.st;  } fn_00adec30(t->rw); return r; }
// as ._Z1fP1TiPjS1_S1_S1_S1_S1_ 00acba88
