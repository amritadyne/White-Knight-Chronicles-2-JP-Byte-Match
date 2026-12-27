#include "wkc2.h"
struct S { char p[292]; float v; };
extern "C" void fn_0053d2fc(S* s, int f) { if (f & 2) s->v -= 0.5f; else if (f & 4) s->v += 0.5f; if (s->v < 1.0f) s->v = 1.0f; }
