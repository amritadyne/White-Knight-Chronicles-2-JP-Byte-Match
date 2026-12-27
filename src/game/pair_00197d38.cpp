#include "wkc2.h"
extern "C" void fn_0007d598(void*); struct B { int a; ~B() { fn_0007d598(this); } }; struct A : B { int b; ~A() { fn_0007d598(this); } }; struct G { char z[1]; char a[1]; }; extern "C" { extern char g_014cb6e0[]; }
extern "C" void fn_00197d38() { A* p = (A*)(g_014cb6e0 + 128); do { p->~A(); --p; } while (p != (A*)(g_014cb6e0 + -8)); }
