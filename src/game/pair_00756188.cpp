#include "wkc2.h"
#include "wkc2.h"
struct S { u8 p0[39297]; u8 a; s16 b, c; char p1[4]; char x[2][128], y[2][128], z8[2][128]; };
extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" void fn_00756188(S* s) { s->b = 0; s->a = 0; s->c = -1; for (int i = 0; i < 2; i++) { fn_00bc2f30(s->x[i], 0, 128); fn_00bc2f30(s->y[i], 0, 128); fn_00bc2f30(s->z8[i], 0, 128); }}
