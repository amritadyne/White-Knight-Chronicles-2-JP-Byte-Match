#include "wkc2.h"
#include "wkc2.h"
struct E8 { u8 a; int b; }; struct PP { char z[17424]; int z0; int z1; E8 t[3]; u8 k; char z2[23]; int p, q, r; char d[64]; }; struct RQ { char z[24]; int id; int z1[2]; PP* p; }; struct EE { int id; int z[3]; u8 st; }; struct MM { char z[24]; int r; char z1[36]; int a, b; char d[64]; int c; u8 e; };
extern "C" { static EE* __attribute__((noinline)) stub_0011d320(PP* p0, int p1) { EE* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_0011e1c4(MM* m, void* x, RQ* q) { PP* p = q->p; EE* e = stub_0011d320(p, 11); if (e && e->id == q->id) { if (m) { if (m->r == 0) { p->t[p->k].a = 0; e->st = 1; } else e->st = 0; } else e->st = 0; } else if (m && m->r == 0) p->t[p->k].a = 0; }
