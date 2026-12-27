#include "wkc2.h"
struct R { u32 k; u32 a[5]; }; inline static R& rf(R* l, int i) { return l[i]; } struct S { char p[2384]; void* d; R* l; u16 z; u16 n; }; extern "C" bool fn_0037a360(void*);
extern "C" R* fn_0042d284(S* s, u32 k) { R* l; l = s->l; if (!s->d) return 0; if (!l) return 0; if (!s->n) return 0; if (!fn_0037a360(s->d)) return 0; int hi; int m; int lo; lo = 0; hi = s->n - 1; while (hi >= lo) { int d = ((hi - lo + 1) >> 1); m = d + lo; R* p = &rf(l, m); if (k == p->k) return p; int x_0 = p->k; if (k < x_0) hi = --m; else lo = ++m;} return 0;}
