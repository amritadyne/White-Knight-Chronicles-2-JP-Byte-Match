#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct X_005526f4 { char p[12]; X_005526f4() __asm__("fn_00556538"); X_005526f4(const X_005526f4&); ~X_005526f4() __asm__("fn_00556554"); };
struct M_005526f4 { int a; char* b; }; struct T_005526f4 { char z[272]; M_005526f4* m; }; struct Y_005526f4 { char z[8]; T_005526f4* t; }; struct G_005526f4 { char z[108]; Y_005526f4* y; }; extern "C" { extern G_005526f4* g_014a54b8; u8 fn_0055b318(X_005526f4*); void* fn_00559880(X_005526f4*); void fn_003fb2e0(void*, void*, int); X_005526f4 __attribute__((noinline)) stub_005526b4() { return X_005526f4(); } }
extern "C" void fn_005526f4() { T_005526f4* t = g_014a54b8->y->t; if (t) { M_005526f4* m = t->m; X_005526f4 x = stub_005526b4(); if (!fn_0055b318(&x)) return; fn_003fb2e0(m->b + 264, fn_00559880(&x), 1); } }
