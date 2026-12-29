#include "wkc2.h"
struct D { char n[32]; u32 k30; u16 a, b; }; struct D2 { char n[34]; u16 k38, k40; }; struct N { N* nx; D2 d; }; struct L { char p[36]; N* hd; int n; };
extern "C" static void __attribute__((noinline)) stub_000be528(L* p0, u16 p1, N* p2, void* p3, u32 p4, u32 p5, u8 p6) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6)); }
extern "C" int fn_000be618(L* l, u16 a, u16 x, u16 y, void* d, u32 e, u32 f, u8 g) { N* n = l->hd; if (!n || !l->n) return 0; for (; n; n = n->nx) { D2* e9 = &n->d; if (e9->k38 == x && e9->k40 == y) stub_000be528(l, a, n, d, e, f, g); } return 1; }
