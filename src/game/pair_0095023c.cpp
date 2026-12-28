#include "wkc2.h"
struct Ref { char** b; u32 o; void* get() const { return *b + o; } }; struct S { char p[176]; u64 z : 1; u64 f : 1; u64 y : 62; }; struct S2 { char p[180]; Ref a, b, c; }; extern "C" { void fn_00952ae4(void*, u32, int); void fn_00952d7c(void*, void*); extern char g_0095023c_f[]; extern u32 g_0095023c_0, g_0095023c_1, g_0095023c_2; }
extern "C" {
extern "C" void fn_0095023c(S2* s) { fn_00952ae4(s->b.get(), g_0095023c_0, 0); fn_00952d7c(s->b.get(), g_0095023c_f); fn_00952ae4(s->c.get(), g_0095023c_1, 0); fn_00952ae4(s->a.get(), g_0095023c_2, 0); ((S*)s)->f = 1; }
}
