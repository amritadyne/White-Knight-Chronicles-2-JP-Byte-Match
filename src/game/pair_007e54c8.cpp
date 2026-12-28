#include "wkc2.h"
struct E { u16 k; char p[134]; }; struct S { char p[4844]; E* e; u16 n; };
extern "C" {
extern "C" E* fn_007e54c8(S* s, short k, int i) { int qi_ = i; if (qi_ >= s->n) return 0; short c = 0; for (int j = 0; j < s->n; j++) { E* e = &s->e[j]; short q = e->k; if (q < 0) continue; if (q != k) continue; if (c++ == qi_) return e; } return 0; }
}
