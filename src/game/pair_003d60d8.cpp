#include "wkc2.h"
struct Q { char p[15968]; u16 a[176]; }; struct S { int z; Q* q; }; extern const char g_003d60d8_0[];
extern "C" u32 fn_003d60d8(S* s) { int n = 0; Q* q = s->q; if (q) for (int i = 175; i >= 0; i--) for (u16 v = q->a[i]; v; v >>= 4) n += g_003d60d8_0[v & 15]; return n; }
