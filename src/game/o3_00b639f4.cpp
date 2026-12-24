extern "C" void stub_any();
#include "wkc2.h"
struct E_00b639f4 { u32 a, b, c, d, e, f, z; u16 h; u8 k, l; u32 i, g, j, m; }; struct T_00b639f4 { int x[4]; u32 b; int y[7]; u32 a; };
void f_00b639f4(T_00b639f4* t, u32 i, u32 x, E_00b639f4* o) { char* e = (char*)((E_00b639f4*)t + i); e += t->a; e += t->b; *o = *(E_00b639f4*)e; o->g = (x & 0x7fffffff) + o->b; o->k = (x & 0x80000000) != 0; }
// as ._Z10f_00b639f4P10T_00b639f4jjP10E_00b639f4 00b639f4
