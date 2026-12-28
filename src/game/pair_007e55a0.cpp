#include "wkc2.h"
struct R { short k; short v[67]; }; struct S { char p[4852]; R* r; u16 n; };
extern "C" {
extern "C" R* fn_007e55a0(S* s, short k, int m) { int qm_ = m; if (s->n <= qm_) return 0; short j = 0; for (int i = 0; i < s->n; i++) { R* r = &s->r[i]; if (r->k < 0) continue; if (r->k != k) continue; if (qm_ == j++) return r; } return 0; }
}
