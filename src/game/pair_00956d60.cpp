#include "wkc2.h"
struct N8 { char c[8]; }; struct E { u32 a, b, c, f, z; char n[8]; u16 h; u16 e; u8 d; }; struct S { char p[804]; E t[48]; }; extern "C" { void fn_00bcc650(char*, const char*); }
extern "C" {
extern "C" int fn_00956d60(S* s, u32 a, u32 b, u32 c, u8 d, u16 e, N8 n, u32 f) { E* e2 = s->t + 48; for (E* p = s->t; e2 > p; p++) if (!p->b) { p->a = a; p->b = b; p->c = c; p->d = d; p->e = e; fn_00bcc650(p->n, n.c); p->h = 0; p->f = f; return 1; } return 0; }
}
