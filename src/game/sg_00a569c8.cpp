#include "wkc2.h"
extern "C" int fn_00bc8710(const char*);
int f_00a569c8(const char** a, int n, int* mx, int lim) { *mx = 0; for (int i = 0; i < n; i++) { if (!a[i]) return 1; int l = fn_00bc8710(a[i]); if (*mx < l) *mx = l; else if (l == 0) return 1; } if (*mx > lim) return 1; return 0; }
// as ._Z10f_00a569c8PPKciPii 00a569c8
