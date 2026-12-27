#include "wkc2.h"
#include "wkc2.h"
struct L { char p0[920]; u16 n; char p1[194]; u32 a[64]; };
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { G1() {} char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[96]; L* l; };
extern "C" u32 __attribute__((noinline)) stub_00423670() { u32 r; asm volatile("" : "=r"(r)); return r; }
extern "C" int fn_004236f4(void*, u32 k) { Y8* y = g_014a54b8->g->y; if (y) { if (stub_00423670() == 0x7b690fd5) return 1; L* l = y->l; for (int i = 0; i != l->n; i++) if (l->a[i] == k) return 1; } return 0; }
