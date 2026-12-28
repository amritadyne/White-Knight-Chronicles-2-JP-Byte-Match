#include "wkc2.h"
struct P { u64 t[2]; void clr() { t[0] = 0; t[1] = 0; } }; struct S { int k; u32 y[3]; P a; char n[64]; bool c[4]; u32 e, f; }; extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" {
extern "C" void fn_006a8e38(S* s) { s->k = -1; s->a.clr(); fn_00bc2f30(s->n, 0, 64); s->c[0] = 0; s->c[1] = 0; s->c[2] = 0; s->e = 0; s->f = 0; }
}
