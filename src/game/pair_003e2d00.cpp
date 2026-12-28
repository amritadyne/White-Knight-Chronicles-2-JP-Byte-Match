#include "wkc2.h"
struct D { u16 y; u8 m, d; u32 z[5]; }; struct X { char p[52]; int n; u16 y; char q[22]; int v; }; struct S { u32 z[2]; X* x; }; struct G { char p[132]; void* m; }; extern "C" { extern G* g_003e2d00_0; int fn_00129564(void*, u64*); void fn_0007b9c8(D*, u64); void fn_0006f4c8(u32, int); int fn_000714ac(int); }
extern "C" {
extern "C" void fn_003e2d00(S* s) { if (!s->x) return; int v = 0; u64 t; if (!fn_00129564(g_003e2d00_0->m, &t)) { D d; fn_0007b9c8(&d, t + 0x35a4e9000ULL); u32 x = d.y * 10000 + d.d; x += (s->x->y + d.m) * 100; int n = s->x->n; v = x; fn_0006f4c8(x, 5); for (int i = 0; n != i; i++) v = fn_000714ac(5); } s->x->v = v; }
}
