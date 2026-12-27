#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; int a[10]; }; struct S { S() {} int z; E* v; void sw(int a, int b) { E t = v[a]; v[a] = v[b]; v[b] = t; } };
extern "C" void fn_0045bc94(S* s, int lo, int hi) { if (hi <= lo) return; int m = (lo + hi) / 2; if (m != lo) s->sw(lo, m); int j = lo; for (int i = lo + 1; i <= hi; i++) { if (s->v[i].k < s->v[lo].k) { if (++j != i) s->sw(j, i); } } if (j != lo) s->sw(lo, j); fn_0045bc94(s, lo, j - 1); fn_0045bc94(s, j + 1, hi); }
