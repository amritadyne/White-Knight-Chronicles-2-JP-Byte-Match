#include "wkc2.h"
extern "C" void fn_00a401b4(u8*, u16);
extern "C" void* fn_00bc8580(void*, const void*, u32);
u32 f_00a44d08(void* p, u32 m, u32* o, u8 t, u16 x, u16 y) { u8 b[512]; u32 n = 3; if (t == 1 || t == 2 || t == 3 || t == 7) { b[0] = t; fn_00a401b4(b + 1, x); if (t == 7) { fn_00a401b4(b + 3, y); n = 5; } } else if (t == 8 || t == 10 || t == 9) { b[0] = t; fn_00a401b4(b + 1, x); } else return 2; if (n > m || !p) return 2; fn_00bc8580(p, b, n); *o = n; return 0; }
// as ._Z10f_00a44d08PvjPjhtt 00a44d08
