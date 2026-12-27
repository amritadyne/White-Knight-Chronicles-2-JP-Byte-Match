#include "wkc2.h"
#include "wkc2.h"
struct P { u32 a; int t; char z[6]; u8 d; }; struct S { char z[520]; int n; char z1[8]; P* a[64]; };
extern "C" { static bool __attribute__((noinline)) stub_002ed844(S* p0, int p1, u32 p2, u32 p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }
extern "C" P* fn_002ed940(S* s) { P* p; int n = s->n; for (int i = 0; i != n; i++) { p = s->a[i]; if (p && !p->d && p->t == 1 && stub_002ed844(s, 1, p->a, 0)) return p; } p = 0; return p; }
