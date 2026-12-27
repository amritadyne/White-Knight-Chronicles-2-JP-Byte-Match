#include "wkc2.h"
struct Q { char p[13552]; int a[16]; }; struct S { int z; Q* q; };
extern "C" int fn_003fa0e0(S* s, int x) { Q* q = s->q; for (int i = 0; i < 16; i++) { if (q->a[i] == x) return 0; if (!q->a[i]) { q->a[i] = x; return 1; } } return 0; }
