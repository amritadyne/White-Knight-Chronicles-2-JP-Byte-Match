#include "wkc2.h"
enum ZE1_ { ZE1__a = -2147483647 - 1, ZE1__b = 0x7fffffff };

enum ZE0_ { ZE0__a = -2147483647 - 1, ZE0__b = 0x7fffffff };

struct M { char p[644]; ZE1_ k; }; struct N { char p[196]; ZE0_ m; }; struct S { char p[4328]; int a4328; char q[72]; M* m; char r[12]; N* n; char t[348]; int st, old; }; extern "C" static bool __attribute__((noinline)) stub_0083feb8(S* p0, int p1, void* p2, int p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

extern "C" {
extern "C" bool fn_00841654(S* s, void* a, int b) { s->old = s->st; s->st = 4; int g = s->m->k; int m; switch (g) { case 6: m = 1; break; case 7: m = 2; break; case 8: m = 3; break; case 13: m = 4; break; default: m = 0; break; } s->n->m = (ZE0_)(m); return stub_0083feb8(s, s->a4328, a, b); }
}
