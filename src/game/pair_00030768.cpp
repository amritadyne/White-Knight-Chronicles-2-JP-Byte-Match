#include "wkc2.h"
#include "wkc2.h"
struct B { u32 f; int z; u32 prev, next; }; struct S { char z[32]; int cnt; int z1[2]; int used; int z2[4]; B* first; B* last; int z3[6]; struct P2 { int a, b; }* tab; int z4[7]; int mode; int z5[2]; u8 on; };
extern "C" { static B* __attribute__((noinline)) stub_0002e9e4(S* p0, B* p1) { B* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" u32 fn_00030768(S* s) { u32 t = 0; for (B* p = s->first; p; p = stub_0002e9e4(s, p)) { u32 f = p->f; if (!(f & 1)) t += (f >> 4) + 16; } if (s->mode == 0) { S::P2* e = s->tab; while (e->a != -1) { e--; t += 8; } t += 8; } return t; }
