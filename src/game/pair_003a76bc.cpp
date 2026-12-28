#include "wkc2.h"
struct S { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void f4(int); virtual void w6_0(); virtual void w6_1(); virtual void* f7(int); }; struct R { char p[216]; void* m; }; extern "C" { extern R* g_003a76bc_0; void fn_00bc5ff0(void*, void*, int); }
extern "C" {
extern "C" void fn_003a76bc(S* s, int on) { if (s->f7(3) && on) fn_00bc5ff0(g_003a76bc_0->m, s->f7(3), 0); s->f4(1); }
}
