#include "wkc2.h"
struct S { char p[118]; u16 id; }; extern u16 g_003f3e64_0;
extern "C" void fn_003f3e64(S* s, int one) { if (one) { s->id = 1; return; } if ((u16)(g_003f3e64_0 - 2) > 32765) g_003f3e64_0 = 2; s->id = g_003f3e64_0++; }
