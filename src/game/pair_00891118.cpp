#include "wkc2.h"
extern "C" struct S { char p[40]; u16 a, b; char q[6]; u16 c; char r[16]; u32 d; char t[26]; u16 e, f, g; char u[8]; u8 on; char v[1655]; u16 k; char w[14]; u16 n; }; extern "C" { int fn_00891118(S* s) { u16 n = s->n; u16 m = n; s->b = 0; s->a = 0; s->c = 0; s->d = 32; if (s->k == 1 && n > 5) m = 5; s->e = m; s->g = n; s->on = 1; return 1; } }
