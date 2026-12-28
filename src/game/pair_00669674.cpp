#include "wkc2.h"
struct P2 { int k; u32 v; }; struct GT { int a[20]; P2 b[12]; }; struct S { char p[36]; void* w; char q[10]; short k; }; extern "C" void fn_005f49e8(void*, u32, int, int); static const GT g_00669674_0 = { {2, 3, 4, 5, 6}, {{2, 100}, {3, 101}, {4, 102}, {5, 103}, {6, 104}, {7, 105}, {8, 106}, {0, 0}} };
extern "C" {
extern "C" void fn_00669674(S* s) { if (s->k == 20) { fn_005f49e8(s->w, 146, 0, 0); return; } int k = g_00669674_0.a[s->k]; for (const P2* e = g_00669674_0.b; e->k; e++) if (({ u32 y_ = k; y_; }) == e->k) { fn_005f49e8(s->w, e->v, 0, 0); return; } }
}
