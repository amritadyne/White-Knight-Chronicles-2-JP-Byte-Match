#include "wkc2.h"
struct E { u32 k; char q[32]; }; struct T { T() {} int a, b, n; E* e; }; 
extern "C" E* fn_004450f4(T* s, u32 k) { __typeof__(s->e) x_2 = s->e; __typeof__(s->e) x_0 = x_2; E* e = x_0; int x_1 = s->n; int n = x_1; int lo = 0, hi = n - 1; while (lo <= hi) { int c; c = (hi - lo + 1) >> 1; long m = lo + c; E* p = (e + m); if (p->k == k) return p; if (k < p->k) hi = m - 1; else lo = m + 1;} return 0;}
