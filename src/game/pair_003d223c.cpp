#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; u16 h; char z[42]; }; struct F { u32 k; int z[2]; u16 z1; u16 c; u16 h; u16 d; int z2; }; struct T { u32 n; int z[3]; E e[128]; u32 m; int z1; F f[384]; u32 q; int z3; char g[20480]; }; struct B { int a; u16 h; }; struct S { int z; T* t; B* b; };
extern "C" { static F* __attribute__((noinline)) stub_003d2130(S* p0, u32 p1) { F* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_003d223c(S* s, u32 k, u16 c) { if (!s->t) return; F* f = stub_003d2130(s, k); if (f) { F* n = s->t->f + s->t->m; for (; f < n && f->k == k; f++) if (!c || f->d == c) f->c = 0; } }
