#include "wkc2.h"
extern "C" struct Q { char p[132]; u8 k; }; struct S { int z; Q* q; }; extern "C" void fn_003faa20(S* s, u8 v) { if ((u32)v > 3) v = 0; s->q->k = v; }
