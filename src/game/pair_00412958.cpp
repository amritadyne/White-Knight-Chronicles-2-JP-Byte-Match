#include "wkc2.h"
struct Q { char p[15150]; u8 n; char q[2561]; char y[6]; u16 h[8]; }; struct S { int z; Q* q; }; static u16 ta[40];
extern "C" void fn_00412958(S* s) { s->q->n = 0; for (const u16* p = ta; *p != 0xffff; p++) s->q->h[s->q->n++] = *p; }
