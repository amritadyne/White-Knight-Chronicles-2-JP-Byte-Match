#include "wkc2.h"
struct M { char p[404]; u32 h; }; struct S { char p[216]; u16 n; }; extern "C" { u32 fn_00048e64(M*, int, int); void fn_0004dfc8(M*, u32, u32, int, bool); }
extern "C" void fn_006fad28(S* s, M* m, s16 k) { u32 h = m->h; for (int i = 0; i < s->n; i++) fn_0004dfc8(m, h, fn_00048e64(m, 120, 190) + i, 1, i == (s16)k); }
