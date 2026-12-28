#include "wkc2.h"
struct E { u32 v[62]; }; struct S { char p[5480]; E e[30]; }; struct SS { char p[5640]; struct { u32 a, b; char q[0]; } x; }; struct EE { char p[160]; struct { u32 a, b; } v[8]; char q[24]; }; struct S2 { char p[5480]; EE e[30]; signed char n, m; }; struct GG { char p[144]; void* h; }; extern "C" { extern GG* g_006affe8_0; void fn_00133390(void*, u32); }
extern "C" {
extern "C" void fn_006affe8(S2* s) { void* h = g_006affe8_0->h; EE* e = s->e; for (int i = 0; i < s->n; i++, e++) for (int j = 0; j < 8; j++) { u32 v = ((EE*)((u32)e + j * 8))->v[0].a; if (v) fn_00133390(h, v); } s->n = 0; s->m = 0; }
}