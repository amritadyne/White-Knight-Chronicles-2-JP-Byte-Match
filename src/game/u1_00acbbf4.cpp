extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct E_00acbbf4 { u32 id; u32 z[132]; };
struct A_00acbbf4 { u32 z[535]; E_00acbbf4* b; u32 q; int n; int cnt() const { return n; } E_00acbbf4& operator[](u32 i) { if (i >= (u32)n) i = 0; return b[i]; } void erase(int i) { E_00acbbf4* e = b + n; for (E_00acbbf4* p = b + i + 1; p != e; p++) p[-1] = p[0]; n--; } };
struct T_00acbbf4 { u32 z[38]; u32 rw[6]; A_00acbbf4 a; };
extern "C" void fn_00adeb80(void*);
extern "C" void fn_00adead4(void*);
extern "C" { static __attribute__((noinline)) int stub_fn_00acaedc(T_00acbbf4* a0, int a1) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1)); stub_any(); return r; } }
extern "C" void fn_00bc8580(void*, const void*, u32);
int f_00acbbf4(T_00acbbf4* t, int id) { int r = 0x80010706; fn_00adeb80(t->rw); int i = stub_fn_00acaedc(t, id); if (likely(i != -1)) { t->a.erase(i); r = 0; } fn_00adead4(t->rw); return r; }
// as ._Z10f_00acbbf4P10T_00acbbf4i 00acbbf4
