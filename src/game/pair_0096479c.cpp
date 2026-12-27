#include "wkc2.h"
struct P { int a, b, c; float d, e; int f, g, h; P& operator=(const P& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; return *this; } };
extern "C" void fn_0096479c(P* s, P p) { *s = p; }
