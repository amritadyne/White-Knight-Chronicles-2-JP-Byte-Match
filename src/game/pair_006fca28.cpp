#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[1264]; u64 a, v; char p1[792]; s16 n; char p2[30]; struct { u8 a, b; } d[12]; };
extern "C" void fn_006fca28(S* s) { if (s->a != 0) { s->n = 0; return; } u64 v = s->v; u64 d = 100000000000ULL; s->n = 0; for (int i = 11; i >= 0; i--) { u64 q = v / d; v -= q * d; d /= 10; if (q) { s->d[s->n].a = i; s->d[s->n].b = q; s->n++; } } }
