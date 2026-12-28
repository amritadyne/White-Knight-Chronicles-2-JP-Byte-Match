#include "wkc2.h"
static char pad_0024438c[80]; extern "C" void* stub_pad_0024438c() { return pad_0024438c; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_0024438c_9[]; } struct Q { char p[72]; u32 a; char q[4]; }; struct S2 { char p[44]; u8 k; char q[551]; u32 h; }; struct GG { char p[120]; void* h; }; extern "C" { extern GG* g_0024438c_0; void fn_0001b238(Q*); void fn_00020fdc(void*, u32, Q*); }
extern "C" {
extern "C" void fn_0024438c(S2* s) { if (!s || !s->h) return; s->k = 15; void* h = g_0024438c_0->h; if (!h) return; static u32 k = fn_000769b4(g_0024438c_9, "fx1860_M\203T\203C\203Y\203\202\203\223\203X\203^\201[\202\314\216\200\202\311\203t\203\211\203b\203V\203\205", 0, -1, 0, 0); Q q; fn_0001b238(&q); q.a = 1; fn_00020fdc(h, k, &q); }
}
