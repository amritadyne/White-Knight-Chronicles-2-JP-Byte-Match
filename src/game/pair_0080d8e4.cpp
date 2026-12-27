#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[272]; int m; char p1[4004]; int q[3][7]; int a, b, c, d, e, f; int g[16]; u8 h; char p2[3]; u64 z9 : 33; u64 k : 1; u64 z8 : 30; };
extern "C" { void fn_00046128(int*); void fn_000368d4(int*, int); }
extern "C" void fn_0080d8e4(S* s) { s->a = -1; s->b = -1; s->c = 0; s->d = 0; s->e = 0; for (int i = 0; i < 16; i++) s->g[i] = -1; s->f = -1; s->h = 0; fn_00046128(&s->m); for (u32 i = 0; i < 3; i++) fn_000368d4(s->q[i], 0); s->k = 0; }
