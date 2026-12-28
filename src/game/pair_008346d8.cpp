#include "wkc2.h"
struct S { char p[272]; char o[4008]; int a, b, st; char q[36]; float t; }; extern "C" { void fn_00bc8a60(S*); void fn_00bc8a70(void*, u32); }
extern "C" {
extern "C" int fn_008346d8(S* s, void* a) { fn_00bc8a60(s); if (s->b == 3) s->st = 2; else if (s->b == 0) s->st = 3; if (s->a == 2) { if (s->b == 2 || s->b == 3) fn_00bc8a70(s->o, (u32)a); } if (s->st != 3) { if (s->st == 2) { s->t -= 0.1f; if (s->t <= 0.0f) s->t = 0.0f; } else { s->t += 0.1f; if (s->t >= 1.0f) { s->t = 1.0f; if (s->st == 0) s->st = 1; } } } return 0; }
}
