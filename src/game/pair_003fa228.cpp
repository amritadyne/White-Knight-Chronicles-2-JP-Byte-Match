#include "wkc2.h"
extern "C" struct Q { char p[136]; int a[32]; }; struct S { int z; Q* q; }; extern "C" int fn_003fa228(S* s) { for (int i = 0; i < 32; i++) s->q->a[i] = 0; return 1; }
