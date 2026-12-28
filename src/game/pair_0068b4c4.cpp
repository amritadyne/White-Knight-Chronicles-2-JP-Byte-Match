#include "wkc2.h"
extern "C" struct R { char p[8]; int k; }; struct S { char p[272]; char m[4096]; int a[8]; }; extern "C" { R* fn_00043548(void*, int); bool fn_0068b4c4(S* s, int k) { int t[3] = {0, 1, 2}; for (int i = 0; i < 2; i++) { R* r = fn_00043548(s->m, s->a[t[i]]); if (!r || r->k != k) return false; } return true; } }
