#include "wkc2.h"
struct A { u32 w[16]; }; struct B { A a, b; }; extern const B g_011b3410;
extern "C" int fn_000f35dc(A* a, A* b) { *a = g_011b3410.a; *b = g_011b3410.b; return 0; }
