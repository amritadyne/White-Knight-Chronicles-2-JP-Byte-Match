#include "wkc2.h"
struct X; struct W { char p[404]; X* t; }; struct O { char p[15180]; s16 x, y; }; struct A { char p[36]; O* o; char q[14756]; u32 cc; char r[4]; s16 x, y; u32 z; u32 e4; bool flag; };
extern "C" { void fn_0004e4d4(W*, X*, u32, int, int); void fn_000506a0(W*, X*, u32, int, int, float, int);
void fn_007b8a94(A* a, W* w) { X* t = w->t; if (a->flag) { a->flag = 0; fn_0004e4d4(w, t, a->cc, a->o->x, a->o->y); fn_000506a0(w, t, a->cc, a->x, a->y, 0.15f, 8); a->e4 = 0; } } }
