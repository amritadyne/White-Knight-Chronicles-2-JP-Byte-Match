#include "wkc2.h"
extern "C" struct Q { u8 *a, *b, *c, *d; void clr() { a = 0; b = 0; c = 0; d = 0; } }; struct S { int z; Q* q; u8* b; u8* g() { return b; } }; extern "C" int fn_00410d44(S* s) { s->q->clr(); *s->b = 0; return 1; }
