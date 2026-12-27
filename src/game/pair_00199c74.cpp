#include "wkc2.h"
extern "C" void fn_0007d598(void*); struct B { int a; ~B() { fn_0007d598(this); } }; struct A : B { int b; ~A() { fn_0007d598(this); } }; struct G { char z[168]; char a[1]; }; extern "C" { extern char g_014cb6e0[]; }
extern "C" void fn_00199c74() { A* a = (A*)(g_014cb6e0 + 168); for (int i = 6; i >= 0; i--) a[i].~A(); }
