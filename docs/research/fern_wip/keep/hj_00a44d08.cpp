#include "wkc2.h"
extern "C" void fn_00a401b4(u8*, u16);
extern "C" void* fn_00bc8580(void*, const void*, u32);
u32 f(void* p, u32 m, u32* o, u8 t, u16 x, u16 y) { u8 b[548]; u32 n; switch (t) { case 1: case 2: case 3: case 7: b[0] = t; fn_00a401b4(b + 1, x); n = 3; if (t == 7) { fn_00a401b4(b + 3, y); n = 5; } break; case 8: case 9: case 10: b[0] = t; fn_00a401b4(b + 1, x); n = 3; break; default: return 2; } if (n > m || !p) return 2; fn_00bc8580(p, b, n); *o = n; return 0; }
// as ._Z1fPvjPjhtt 00a44d08
