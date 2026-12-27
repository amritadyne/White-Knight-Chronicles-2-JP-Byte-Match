#include "wkc2.h"
#include "wkc2.h"
struct Q { int a, b, c, d; void clr() { b = 0; c = 0; d = 0; a = 0; } }; struct S { int z[2]; int x, y; char q[24]; Q r[6]; int n; };
extern "C" void fn_00085244(S*);
extern "C" { static void __attribute__((noinline)) stub_0018adfc(void* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_0018ae24(S* s) { s->r[5].clr(); s->r[4].clr(); s->r[3].clr(); s->r[2].clr(); s->r[1].clr(); s->r[0].clr(); fn_00085244(s); s->x = 0; s->y = 0; stub_0018adfc(s->q); s->n = 0; }
