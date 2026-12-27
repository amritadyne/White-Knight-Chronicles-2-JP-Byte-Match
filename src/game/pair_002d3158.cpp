#include "wkc2.h"
struct R { int* p; R(int* q) : p(q) { if (p) ++*(volatile int*)p, *(volatile int*)p; } R(const R& o) : p(o.p) { if (p) ++*p; } }; struct E { int k; int* p; E* n; }; struct L { int z; E* h; };
extern "C" R fn_002d3158(L* l, int k) { for (E* e = l->h; e; e = e->n) if (e->k == k) return R(e->p); return R(0); }
