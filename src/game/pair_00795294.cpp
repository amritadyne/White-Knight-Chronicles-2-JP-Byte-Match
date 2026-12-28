#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, unsigned long); struct TB { int a; s16 h; char p[2]; u8 b, c, d, e; }; template <int N> struct T : TB { char q[N - 12]; void clr() { fn_00bc2f30(this, 0, N); a = 0; b = 0; c = 0; d = 0; h = 1000; e = 0; } }; struct S { char p[36]; T<996> a; bool z1; char p1[7]; T<262192> b; bool z2; char p2[3]; char c[1412]; char p3[232]; bool y0, y1, y2; };
extern "C" void fn_00795294(S* s) { s->a.clr(); s->z1 = 0; s->b.clr(); s->z2 = 0; fn_00bc2f30(s->c, 0, 1412); s->y0 = 0; s->y1 = 0; s->y2 = 0; }
