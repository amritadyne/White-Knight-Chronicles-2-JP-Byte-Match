#include "wkc2.h"
struct K { u16 t; char p[2]; int v; char q[312]; int get() { return (u16)(t - 1) <= 1 ? v : 31; } }; struct S { char p[1032]; K k[2]; };
extern "C" {
extern "C" int fn_002a9838(S* s) { int a = 31, r = -1; for (int i = 0; i < 2; i++) if ((u16)(s->k[i].t - 1) <= 1 && s->k[i].v < a) { a = s->k[i].v; r = i; } return r; }
}
