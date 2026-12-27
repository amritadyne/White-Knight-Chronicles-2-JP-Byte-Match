#include "wkc2.h"
extern "C" struct P2 { int a, b; void clr() { a = -1; b = -1; } }; struct S { char p[271668]; P2 v; }; extern "C" void fn_002917c8(S* s) { s->v.clr(); }
