#include "wkc2.h"
struct E { char p[4]; u32 k; char q[4]; }; 
extern "C" E* fn_0045163c(void* s, E* e, int n, u32 k) {  int lo = 0, hi = n - 1; while (lo <= hi) { int c = (hi - lo + 1) >> 1; int m = c + lo; E* p = &e[m]; if (p->k == k) return p; if (k < p->k) hi = m - 1; else lo = m + 1; } return 0; }
