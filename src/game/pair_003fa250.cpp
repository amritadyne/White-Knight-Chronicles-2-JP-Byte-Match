#include "wkc2.h"
struct Q { int a, b, c; }; struct S { int z; Q* q; };
extern "C" u16 fn_003fa250(S* s) { Q* q = s->q; u16 n = 0; if (q->a) n++; if (q->b) n++; if (q->c) n++; return n; }
