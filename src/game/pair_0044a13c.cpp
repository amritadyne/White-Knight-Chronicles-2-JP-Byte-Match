#include "wkc2.h"
extern "C" { bool fn_0037a360(void*); struct E { u32 key; char p[40]; }; struct S { char p[1308]; void* d; int z; int n; E* e; char q[34]; bool a, b, c, d1, e1, f1; };
extern "C" E* fn_0044a13c(S* a, u32 key) { if (!a->e1) if (!a->a) if (!a->c) return 0; if (!key) return 0; if (!a->e) return 0; if (!a->n) return 0; if (!a->d) return 0; if (!fn_0037a360(a->d)) return 0; int lo = 0; int hi = a->n - 1; while (lo <= hi) { int m = lo + (hi - lo + 1) / 2; E* e = &a->e[m]; if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1; } return 0; } }
