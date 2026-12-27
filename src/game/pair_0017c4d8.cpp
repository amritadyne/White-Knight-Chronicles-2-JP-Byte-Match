#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[1332]; float a, b, t; };
extern "C" void fn_00157ff0(S*, float);
extern "C" void fn_0017c4d8(S* s, float dt) { fn_00157ff0(s, dt); if (dt > 0) { if (s->t > 0) { s->a += dt; if (s->a > s->b) s->a = s->b; s->t -= dt; if (s->t < 0) s->t = 0; } else if (s->a > 0) { s->a -= dt; if (s->a < 0) { s->a = 0; s->b = 2.0f; } s->t = 0; } } }
