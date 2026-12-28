#include "wkc2.h"
struct E { u16 z; short k; u16 y; }; struct S { char p[4860]; E* e; u16 n; };
extern "C" {
extern "C" E* fn_007e573c(S* s, short k, int i) { int qi_ = i; if (qi_ >= s->n) return 0; short c = 0; for (int j = 0; j < s->n; j++) { E* e = &s->e[j]; if ((short)e->k >= 0 && (short)e->k == k) { if (c == qi_) return e; c++; } } return 0; }
}
