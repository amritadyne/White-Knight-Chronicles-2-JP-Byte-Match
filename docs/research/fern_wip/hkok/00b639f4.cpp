extern "C" void stub_any();
#include "wkc2.h"
struct E { u32 a, b, c, d, e, f, z; u16 h; u8 k, l; u32 i, g, j, m; }; struct T { int x[4]; u32 b; int y[7]; u32 a; };
void f(T* t, u32 i, u32 x, E* o) { char* e = (char*)((E*)t + i); e += t->a; e += t->b; *o = *(E*)e; o->g = (x & 0x7fffffff) + o->b; o->k = (x & 0x80000000) != 0; }
// as ._Z1fP1TjjP1E 00b639f4
