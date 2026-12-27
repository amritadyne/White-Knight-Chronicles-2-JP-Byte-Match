#include "wkc2.h"
struct Q { char p[1472]; u16 h[8]; char r[704]; char b[512]; }; struct S { int z[2]; Q* q; };
extern "C" int fn_003d7394(S* s) { Q* q = s->q; if (!q) return 0; for (int i = 7; i >= 0; i--) q->h[i] = 0; __builtin_memset(q->b, 0, 512); return 1; }
