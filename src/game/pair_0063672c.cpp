#include "wkc2.h"
struct C4 { u16 a, b, c, d; C4& operator=(const C4& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } }; struct T { u16 a[9]; }; struct S { char p[190]; T t; };
extern "C" void fn_0063672c(S* s, const T* o) { s->t = *o; }
