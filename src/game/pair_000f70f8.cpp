#include "wkc2.h"
extern "C" struct Q { char p[20932]; volatile u32 k; }; struct S { int a; u32 b; Q* q; }; extern "C" void fn_000f70f8(S* s) { if (s->q) { u32 o = s->q->k; s->q->k = s->b; } }
