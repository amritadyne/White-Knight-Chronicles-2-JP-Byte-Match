#include "wkc2.h"
struct S { char p[48]; float t; u8 st; signed char n; }; struct K { char p[1436]; float up, hi, dn, lo; }; struct G { char p[136]; K* k; }; extern "C" extern G* g_005c9660_0;
extern "C" {
extern "C" int fn_005c9660(S* s) {  K* k = g_005c9660_0->k; int r = 0; switch (s->st) { case 1: s->t += k->up; if (s->t >= k->hi) { s->t = k->hi; s->st = 2; s->n = 2; } break; case 2: if (s->n > 0) s->n--; else { s->t -= k->dn; if (s->t <= k->lo) { s->t = k->lo; s->st = 3; } } break; case 3: r = 1; break; } return r;  }
}
