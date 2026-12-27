#include "wkc2.h"
struct S { char p[1208]; float x, y; int q; union { int t; float tf; }; int r; float z; int u[2]; union { u64 w; struct { u8 a, b; }; }; };
extern "C" void fn_0017b90c(S* s) { s->w &= ~0xc000ULL; s->t = 0; s->a = 1; s->b = 1; if (s->x >= 0.69813174f && s->y >= 0.69813174f) { s->tf = s->z; s->a = 2; } }
