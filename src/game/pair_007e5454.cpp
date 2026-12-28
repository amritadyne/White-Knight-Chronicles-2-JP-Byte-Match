#include "wkc2.h"
struct R { short k; short v[64]; }; struct S { char p[4836]; R* r; u16 n; };
extern "C" {
extern "C" short* fn_007e5454(S* s, short k, int m) { int qm_ = m; if (qm_ >= s->n) return 0; short j = 0; for (int i = 0; i < s->n; i++) { R* r = &s->r[i]; if (r->k < 0) continue; if (r->k != k) continue; if (qm_ == j++) return r->v; } return 0; }
}
