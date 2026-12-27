#include "wkc2.h"
extern "C" struct V { int a; union { int b; u16 h; }; union { int c; u8 d[4]; }; int e; void clr() { c = 0; b = 0; d[3] = 0; h = 1000; e = 0; a = 0; d[0] = 0; d[1] = 0; d[2] = 0; } }; struct S { char p[1328]; V v; }; extern "C" void fn_007ad494(S* s) { s->v.clr(); }
