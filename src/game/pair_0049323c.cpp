#include "wkc2.h"
struct E { char p[36]; u32 h; char q[20]; }; struct G { u32 z[2]; u32 a, b; int i; E* e; E* cur() { if (!e || !b || !a) return 0; return &e[i]; } }; extern "C" { extern G* g_0049323c_0; const char* fn_00041bd0(void*); u32 fn_0003f3ec(const char*, const char*); }
extern "C" {
extern "C" int fn_0049323c(void* a) { G* g = g_0049323c_0; if (!g->e || !g->b || !g->a) return 0; E* e = &g->e[g->i]; const char* n = fn_00041bd0(a); if (n && e) e->h = fn_0003f3ec(n, n); return 1; }
}
