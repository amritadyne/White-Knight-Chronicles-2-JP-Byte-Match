#include "wkc2.h"
struct R { u64 k; u32 a; void* v; }; struct S { void* d; int z; int n; int y; R* l; }; extern "C" bool fn_0037a360(void*);
extern "C" void* fn_004a6a4c(S* s, u64* kp) { u64 k = *kp; if (!k) return 0; if (!s->l) return 0; if (!s->n) return 0; if (!s->d) return 0; if (!fn_0037a360(s->d)) return 0; int lo = 0; int hi = s->n - 1; while (lo <= hi) { int m = lo + (hi - lo + 1) / 2; R* e = &s->l[m]; if (e->k == k) return e->v; if (e->k > k) hi = m - 1; else lo = m + 1; } return 0; }
