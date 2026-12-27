#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[32]; s16 a, b; float k, x, y; char p1[12]; u32 z9 : 30; u32 on : 1; u32 z8 : 1; };
extern "C" void fn_005e0ff8(S* s, float t) { if (!s->on) return; t = 1.0f / (t * s->k); u32 f = 0; s->x -= t; if (s->x <= 0.0f) { s->x = 0.0f; f |= 1; } s->y += t; if (s->y >= 1.0f) { s->y = 1.0f; f |= 2; } if ((f & 1) && (f & 2)) { s->on = 0; s->x = 1.0f; s->y = 0.0f; s->a = s->b; s->b = -1; } }
