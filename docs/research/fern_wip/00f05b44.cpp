#include "wkc2.h"
extern "C" {
#include "wkc2_vmath.h"
struct A { int f_0; float f_4; char p[24]; hk_col f_20; };
void fn_00cc0324(void*, vf4);
void fn_00f05b44(A* a, float f) { float o = a->f_4; a->f_4 = f; float r = f / o; fn_00cc0324(&a->f_20, hk_float(r)); }
}
