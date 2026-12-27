#include "wkc2.h"
#include "wkc2.h"
struct M; struct S { char z[40]; int a; char z1[76]; u32 u; char z2[192]; s16 x, y; }; extern float g_011af8e0; extern "C" { void fn_00bc8cc0(M*, u32, u32, int, s16*, s16*); void fn_00bc8110(M*, u32, u32, int, int); void fn_00bc8640(M*, u32, u32, float, float, int); void fn_00bc8090(void*); }
extern "C" void fn_0087b360(S* s, M* m, u32 v) { fn_00bc8cc0(m, v, 395, 0, &s->x, &s->y); fn_00bc8110(m, v, 395, 1, 1); fn_00bc8110(m, v, 406, 1, 1); fn_00bc8640(m, v, s->u, 1.0f, g_011af8e0, 1); fn_00bc8090(&s->a); }
