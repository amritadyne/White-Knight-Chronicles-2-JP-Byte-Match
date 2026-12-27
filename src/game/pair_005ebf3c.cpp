#include "wkc2.h"
struct Q { char p[1884]; u32 f : 1, y : 31; }; struct S { char p[8]; int v; char r[4112]; Q* q; char t[316]; int k; }; extern "C" void fn_00641510(void*, void*);
extern "C" void fn_005ebf3c(S* s) { if (!s->q) return; if (s->k == 3) fn_00641510(s->q, &s->v); s->q->f = 0; }
