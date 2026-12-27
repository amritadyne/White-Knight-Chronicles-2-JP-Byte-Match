#include "wkc2.h"
struct S { char p[1208]; float x, y; int q; union { int t; float tf; }; int r; float z; int u[2]; union { u64 w; struct { u8 a, b; }; }; };
extern "C" void fn_0017b9c0(S* s) { s->w &= ~0xc000ULL; s->a = 3; s->b = 2; s->tf = 0.0f; if (s->x <= 0.0f && s->y <= 0.0f) { s->tf = s->z; s->a = 4; } }
