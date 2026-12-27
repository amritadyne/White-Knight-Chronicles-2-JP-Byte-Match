#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, unsigned long);
template<int N> struct C { int a; s16 b; char p[2]; bool c, d, e, f; char r[N - 12]; int init() { fn_00bc2f30(this, 0, sizeof *this); a = 0; b = 1000; c = 0; d = 0; e = 0; f = 0;} };
struct S { char z[1040]; C<37336> x; bool fx; bool z1[7]; C<75056> y; bool fy; };
extern "C" int fn_007a1878(S* s) { s->fx = 0; s->x.init(); s->fy = 0; s->y.init(); }

