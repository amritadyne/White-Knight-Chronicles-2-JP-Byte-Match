extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct E { u32 id; u32 z[132]; };
struct A { u32 z[535]; E* b; u32 q; int n; int cnt() const { return n; } E& operator[](u32 i) { if (i >= (u32)n) i = 0; return b[i]; } void erase(int i) { E* e = b + n; for (E* p = b + i + 1; p != e; p++) p[-1] = p[0]; n--; } };
struct T { u32 z[38]; u32 rw[6]; A a; };
extern "C" void fn_00adeb80(void*);
extern "C" void fn_00adead4(void*);
extern "C" { static __attribute__((noinline)) int fn_00acaedc(T* a0, int a1) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" void fn_00bc8580(void*, const void*, u32);
int f(T* t, int id) { int r = 0x80010706; fn_00adeb80(t->rw); int i = fn_00acaedc(t, id); if (likely(i != -1)) { t->a.erase(i); r = 0; } fn_00adead4(t->rw); return r; }
// as ._Z1fP1Ti 00acbbf4
