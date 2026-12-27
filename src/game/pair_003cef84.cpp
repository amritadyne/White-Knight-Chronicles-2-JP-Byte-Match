#include "wkc2.h"
extern "C" struct Q { char p[9194]; u16 h[32]; }; struct S { int z; Q* a; void* b; }; extern "C" void fn_003cef84(S* s) { if (!s->a || !s->b) return; Q* q = s->a; for (int i = 0; i < 32; i++) q->h[31 - i] = 0; }
