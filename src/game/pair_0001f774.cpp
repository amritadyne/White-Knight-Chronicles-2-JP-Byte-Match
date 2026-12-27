#include "wkc2.h"
struct C { float a; int b, c, d; void clr() { a = 1.0f; b = 0; c = 0; d = 0; } }; struct S { int z; C a, b, c; float k; };
extern "C" void fn_0001f774(S* s) { s->k = 0; s->a.clr(); s->b.clr(); s->c.clr(); }
