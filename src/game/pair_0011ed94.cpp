#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; char d[256]; }; struct A { char z[16572]; E* e; u16* n; u16 m; }; struct R { char z[24]; int a; int z0; u32 k; char z1[32]; char d[256]; char z2[4]; u8 f; }; struct K { char z[24]; int h; char z1[8]; A* a; }; struct L { int h; char z[12]; u8 r; }; extern "C" void fn_00bc2ee0(void*, const void*, u32);
extern "C" { static L* __attribute__((noinline)) stub_0011d320(A* p0, int p1) { L* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_0011ed94(R* r, int, K* k) { A* a = k->a; L* l = stub_0011d320(a, 5); if (l && l->h == k->h) { if (r) { if (r->a == 0) { if (*a->n < a->m) { E* e = &a->e[*a->n]; e->k = r->k; fn_00bc2ee0(e->d, r->d, 256); ++*a->n; } } else l->r = 0; if (r->f) l->r = 1; } else l->r = 0; } }
