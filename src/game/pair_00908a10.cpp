#include "wkc2.h"
struct O; struct S { char p[36]; O* o; char q[101]; u8 b141; }; struct TT { u32 a, b, c, d; }; extern "C" { extern TT g_0150c1a0; u8 fn_008f75f4(O*); u8 fn_008f74e0(O*); u32 fn_008f5b1c(O*, u32); void fn_008f85f0(O*, u32); }
static inline void set(S* s, u32 k) { O* o = s->o; fn_008f85f0(o, fn_008f5b1c(o, k)); }
extern "C" void fn_00908a10(S* s) { u32 k = g_0150c1a0.a; if (fn_008f75f4(s->o)) { if (s->b141) { if (fn_008f74e0(s->o)) k = g_0150c1a0.b; else k = g_0150c1a0.c; } else k = g_0150c1a0.d; } O* o = s->o; fn_008f85f0(o, fn_008f5b1c(o, k)); }
