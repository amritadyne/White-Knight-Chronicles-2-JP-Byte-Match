#include "wkc2.h"
struct S { char p[3784]; int f; char q[40]; int a[12]; };
extern "C" int fn_0038c3a8(S* s, int x, int m) { if (!x) return 0; if (m != 1 && m != 2 && (m != 3 || s->f >= 0)) return 0; for (int i = 0; i < 12; i++) if (s->a[i] == x) return 1; return 0; }
