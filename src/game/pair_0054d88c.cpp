#include "wkc2.h"
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual u32 id(); }; struct Q { u32 z[3]; int k; }; extern "C" { extern char g_0054d88c_0[], g_0054d88c_1[]; void* fn_00549058(); void* fn_003a21f4(void*, void*, int); V* fn_003e44fc(void*, void*); Q* fn_00bc3e60(V*, void*, void*, int); void fn_003e91fc(void*, u32, int); }
extern "C" {
extern "C" void fn_0054d88c(void* s, void* a) { void* m = fn_00549058(); if (!m) return; void* t = fn_003a21f4(m, a, 3); V* v = fn_003e44fc(t, s); if (!v) return; Q* q = fn_00bc3e60(v, g_0054d88c_0, g_0054d88c_1, 0); if (!q || !q->k) return; fn_003e91fc(t, v->id(), 1); }
}
