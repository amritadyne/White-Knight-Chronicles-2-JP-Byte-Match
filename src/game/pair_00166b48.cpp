#include "wkc2.h"
#include "wkc2.h"
struct T { int z; int m[80][12]; };
struct S { char p0[292]; T t; char p1[108]; int x[6]; int y[6]; char p2[16]; u16 k[6]; };
extern "C" void fn_00166b48(S* s, int a, int b) { if (a > 5 || b > 5) return; T* t = &s->t; for (int i = 0; i < 80; i++) t->m[i][a] = t->m[i][b]; s->x[a] = s->x[b]; s->y[a] = s->y[b]; s->k[a] = s->k[b]; }
