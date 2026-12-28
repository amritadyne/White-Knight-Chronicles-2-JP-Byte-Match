#include "wkc2.h"
struct T6 { u32 t[6]; void clr() { t[0] = 0; t[1] = 0; t[2] = 0; t[3] = 0; t[4] = 0; t[5] = 0; } }; struct S { char p[16380]; u8 f; char q[4]; signed char k; char r[1046]; T6 t; };
extern "C" {
extern "C" int fn_0011f3f0(S* s) { if (s->k == -1) return 1; if (s->k == 1) { s->f = 1; T6* t = &s->t; t->clr(); return 1; } s->f = 0; return 0; }
}
