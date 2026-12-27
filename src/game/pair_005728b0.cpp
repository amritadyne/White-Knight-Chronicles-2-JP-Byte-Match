#include "wkc2.h"
struct E { u32 v; char p[20]; }; struct K { char p[27352]; E e[64]; }; struct S { K* k; };
extern "C" int fn_005728b0(S* s) { u32 m = -1; int r = -1; for (int i = 0; i < 64; i++) if (m > s->k->e[i].v) { m = s->k->e[i].v; r = i; } return r; }
