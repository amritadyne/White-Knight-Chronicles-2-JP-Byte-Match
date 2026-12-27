#include "wkc2.h"
struct A { u32 a; u16 b, c; u8 d; float e; int f; A& operator=(const A& o) { a = o.a; b = o.b; d = o.d; c = o.c; e = o.e; f = o.f; return *this; } };
extern "C" void fn_003706fc(A* s, A a) { *s = a; }
