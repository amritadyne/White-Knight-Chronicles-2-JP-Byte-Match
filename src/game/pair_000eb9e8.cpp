#include "wkc2.h"
extern "C" { extern const char g_000eb9e8_0[], g_000eb9e8_1[], g_000eb9e8_2[]; } struct S { char p[28]; u32 h; }; extern "C" { int fn_010596a8(u32); int fn_00bc4a20(const char*, const char*, u32, const char*, int); }
extern "C" {
int fn_000eb9e8(S* s, int n) { const char* m = g_000eb9e8_0; while (n--) { int r = fn_010596a8(s->h); if (r < 0) { fn_00bc4a20(g_000eb9e8_1, m, r, g_000eb9e8_2, 901); return r; } } return 0; }
}
