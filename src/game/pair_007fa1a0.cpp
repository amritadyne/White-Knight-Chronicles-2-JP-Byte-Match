#include "wkc2.h"
extern "C" { void fn_00046278(void*); u8 fn_007e60c0(void*); struct B { u16 on; char p[38]; u16 a, b, c, d; char q[8]; u16 e, f, g, h; char r[12]; }; struct S { char p[1256]; void* m; B b[3]; };
extern "C" int fn_007fa1a0(S* s) { for (int i = 0; i < 3; i++) fn_00046278(&s->b[i]); int x = 8, y = 0; if (!fn_007e60c0(s->m)) { x = 8; y = 0; } else { x = 9; y = 9; }
s->b[0].on = 1;
s->b[0].e = 2; s->b[0].f = x; s->b[0].a = 2; s->b[0].b = x; s->b[0].h = y; s->b[0].d = y;
return 1; } }
