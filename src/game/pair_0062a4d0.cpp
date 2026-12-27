#include "wkc2.h"
struct S { char p[40]; int x[7]; int g; char q[24]; u16 b, a, d, c; char r[8]; u8 f; char t[89]; u16 n; }; extern "C" void fn_00046278(void*); 
extern "C" int fn_0062a4d0(S* s) { fn_00046278(&s->x); u16 n = s->n; s->g = 1; s->f = 1; s->a = n; if (n < 16) s->c = 16; else s->c = n; s->d = 2; s->b = 2; return 1; }
