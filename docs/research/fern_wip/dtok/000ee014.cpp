#include "wkc2_ref.h"

extern "C" void fn_000e95a0(void*);
struct Q { int a, b; int c; };
struct T { char p[112]; Q* q; Res r; };
extern "C" int fn_000ee014(T* t) { if (t->q) { t->q->c = 0; t->r = Res(); t->q = 0; } fn_000e95a0(t); return 0; }
// as .fn_000ee014 000ee014
