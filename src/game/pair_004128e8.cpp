#include "wkc2.h"
struct Q { char p[15150]; u8 n; char q[2567]; u16 h[8]; }; struct S { int z; Q* q; };
extern "C" int fn_004128e8(S* s, int x) { if (!x) return 0; Q* q = s->q; u32 n = q->n; const u16* p = q->h; if (n) for (int i = 0; i < (int)n; i++, p++) if (*p == x) return 1; return 0; }
