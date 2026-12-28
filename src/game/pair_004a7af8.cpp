#include "wkc2.h"
struct C2 { u32 a, b; }; struct E { char p[20]; u32* v; u32 n; char q[28]; }; struct R { u32 z[2]; void* a; E* e; u32 y; int i; }; extern "C" { extern R* g_004a7af8_0; void* fn_0037a39c(void*, int); u32* fn_00031c3c(void*, u32, int, int); u32 fn_00041b4c(C2*); }
extern "C" {
extern "C" int fn_004a7af8(C2* s, int n) { if (!n) return 0; void* h = fn_0037a39c(g_004a7af8_0->a, 0); E* e = &g_004a7af8_0->e[g_004a7af8_0->i]; u32* p = fn_00031c3c(h, n * 4, 16, 0); e->n = n; for (u32 i = 0; n != i; i++) p[i] = fn_00041b4c(s++); e->v = p;  }
}
