#include "wkc2.h"
extern "C" struct S { u32* p; u32 n; }; extern "C" void fn_0007db14(S* s, u8 v) { if (!s->p) return; u32* p = s->p; u32 n = s->n >> 5; u32 x = v ? -1 : 0; for (u32 i = 0; i < n; i++) p[i] = x; }
