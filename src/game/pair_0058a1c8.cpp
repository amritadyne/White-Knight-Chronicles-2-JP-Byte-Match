#include "wkc2.h"
struct E { int a[7]; }; struct L { E e[64]; long n; E* last() { return &e[n - 1]; } }; struct T { char p[1088]; L l; }; struct H { int v; }; struct S { int z[2]; int h; }; extern "C" s8 fn_00431684(void*, int); extern "C" void fn_005c1ecc(void*, float);
extern "C" void fn_0058a1c8(S* s, T** t) { H h; h.v = s->h; E* e = (*t)->l.last(); fn_005c1ecc(e, (float)fn_00431684(&h, 0)); }
