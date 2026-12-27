#include "wkc2.h"
extern "C" void fn_0007d598(void*); struct B { int a; ~B() { fn_0007d598(this); } }; struct A : B { int b; ~A() { fn_0007d598(this); } }; struct G { char z[224]; char a[1]; }; extern "C" { extern char g_014cb6e0[]; }
extern "C" void fn_00199cf8() { A* a = (A*)(g_014cb6e0 + 224); for (int i = 2; i >= 0; i--) a[i].~A(); }
