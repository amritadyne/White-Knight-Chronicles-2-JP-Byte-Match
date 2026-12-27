#include "wkc2.h"
struct S; struct R;
extern "C" { static R* __attribute__((noinline)) stub_005dadec(S* a0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
struct R { char a[32], b[32], c[32]; int n; }; enum EB { E0, E1 }; extern "C" { char* fn_00bc31f0(char*, const char*); }
inline void zz(char* p) { __builtin_memset(p, 0, 32); }
extern "C" EB fn_005df4f4(S* s, const char* n) {  R* r = stub_005dadec((S*)s); if (!r) return (EB)0; zz(r->a); zz(r->b); r->n = 9; zz(r->c); fn_00bc31f0(r->c, n); return (EB)1; }
