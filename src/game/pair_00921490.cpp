#include "wkc2.h"
struct S { char p[144]; int st; }; struct W { char p[404]; u32 id; }; extern "C" { extern const float g_00921490_0, g_00921490_1; void fn_00bca2d0(W*, u32, int, int, float, int); void fn_00bc95c0(W*, u32, int); void fn_00bc8640(W*, u32, int, float, float, int); void fn_00bca4b0(W*, u32, int); }
extern "C" {
extern "C" void fn_00921490(S* s, W* w, int k) { u32 id = w->id; fn_00bca2d0(w, id, 132, k, g_00921490_0, 4); fn_00bc95c0(w, id, 132); fn_00bc8640(w, id, 132, 0.0f, g_00921490_1, 8); if (s->st == 3) { fn_00bca4b0(w, id, 227); fn_00bca2d0(w, id, 227, 485, g_00921490_0, 8); } }
}
