#include "wkc2.h"
struct E { int z; u32 k; char q[32]; };
extern "C" E* fn_00487c18(void* s, u32 k, E* e, int n) { if (!e) return 0; if (!n) return 0; int lo = 0, hi = n - 1; while (lo <= hi) { int c = (hi - lo + 1) >> 1; int m = c + lo; E* p = &e[m]; if (p->k == k) return p; if (k < p->k) hi = m - 1; else lo = m + 1; } return 0; }
