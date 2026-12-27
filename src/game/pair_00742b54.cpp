#include "wkc2.h"
extern "C" { void fn_0004daa4(void*, u32, int, u16*, u16*); void fn_000506a0(void*, u32, u32, int, int, float, int); struct W { char p[404]; u32 v; }; struct A { char p[348]; u32 n; u32 k; char q[8]; u16 x, y; };
void fn_00742b54(A* a, W* w, int i) { u16 l[2]; u32 v = w->v; fn_0004daa4(w, v, i, &l[0], &l[1]);
a->x = l[0] - 40;
a->y = l[1] - 40;
if (a->n <= 1) { a->x = l[0] - 28; a->y = l[1] - 28; } fn_000506a0(w, v, a->k, (s16)a->x, (s16)a->y, 0.15f, 8); } }
