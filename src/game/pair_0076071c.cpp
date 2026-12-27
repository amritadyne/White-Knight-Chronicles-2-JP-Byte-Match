#include "wkc2.h"
extern "C" struct M { char z[404]; u32 id; }; struct S { char z[70728]; u32 p; }; extern "C" void fn_0004dfc8(M*, u32, u32, int, bool); extern "C" void fn_0076071c(S* s, M* m, int k) { u32 id = m->id; for (int i = 0; i < 13; i++) fn_0004dfc8(m, id, s->p + i, 1, k > i); }
