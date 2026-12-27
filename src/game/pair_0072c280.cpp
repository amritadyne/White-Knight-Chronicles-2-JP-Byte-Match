#include "wkc2.h"
#include "wkc2.h"
struct U5 { s16 c, d; u8 e; u8 f[10]; u8 z9[2]; bool g; void cl() { c = 0; d = 0; e = 0; for (int i = 0; i != 10; i++) f[i] = 0; } }; struct S { char p0[148]; u8 a; u8 z8; s16 b; char t[16][128]; char p1[14]; U5 u; };
extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" void fn_0072c280(S* s) { s->a = 1; s->b = 0; for (int i = 0; i < 16; i++) fn_00bc2f30(s->t[i], 0, 128); s->u.cl(); s->u.g = 0; }
