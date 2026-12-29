#include "wkc2.h"
extern "C" void fn_00035ad4(u32);
struct S { char p[4064]; int a, a1, b, c, b1, c1, d, d1, e, e1, f, f1; };
extern "C" void fn_005ee268(S* s) { if (s->a == 1) { fn_00035ad4(s->a1); s->a = 0; s->a1 = -1; } if (s->b == 1) { fn_00035ad4(s->b1); s->b = 0; s->b1 = -1; } if (s->c == 1) { fn_00035ad4(s->c1); s->c = 0; s->c1 = -1; }
if (s->d == 1) { fn_00035ad4(s->d1); s->d = 0; s->d1 = -1; } if (s->e == 1) { fn_00035ad4(s->e1); s->e = 0; s->e1 = -1; } if (s->f == 1) { fn_00035ad4(s->f1); s->f1 = 0; } }
