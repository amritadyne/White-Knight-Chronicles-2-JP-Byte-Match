#include "wkc2.h"
struct S; struct X; struct K4; struct E { u32 k0; K4* k4; }; struct F { float a[6]; float b[8]; }; struct L { s8 b[6]; u8 b6; char p[5]; }; struct W { u16 a, b; };
extern "C" static u8 __attribute__((noinline)) stub_0055f034(X* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" L* fn_005b0460(K4*);
extern "C" int fn_005b00a4(K4*);
extern "C" W* fn_005b04dc(K4*, L*);
extern "C" u8 fn_005a2e34(E*, u16, u16);
extern "C" float fn_005a2b20(float);

extern "C" void fn_0056174c(S* s, X* x, int z, E* e, F* f, float t) { u8 k = stub_0055f034(x); if (k != 255) f->b[k] = t; if (e && e->k4) { L* l = fn_005b0460(e->k4); int n = fn_005b00a4(e->k4); for (int i = 0; i != n; i++, l++) { if (l->b6) { W* w = fn_005b04dc(e->k4, l); for (int j = 0; j < (s8)l->b6; j++, w++) if (!fn_005a2e34(e, w->a, w->b)) goto nx; for (int j = 0; j < 6; j++) f->a[j] -= fn_005a2b20(l->b[j]); } nx: ; } } }
