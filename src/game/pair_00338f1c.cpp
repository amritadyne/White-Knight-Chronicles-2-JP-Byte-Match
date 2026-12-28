#include "wkc2.h"
struct C2 { u32 a, b; }; struct G { char p[120]; void* m; }; struct R { void* m; }; extern "C" { extern G* g_00338f1c_0; extern R* g_00338f1c_1; int fn_0003f9e4(C2*); void fn_00027848(void*, u32, int, int, int); void fn_002e26a8(void*, int); void fn_002ef054(void*, int); void fn_002e2744(void*, int); int fn_002e2738(void*, int); void fn_002eefb0(void*); }
extern "C" {
extern "C" int fn_00338f1c(C2* s, int n) { int k = fn_0003f9e4(s++); if (n > 1 && fn_0003f9e4(s)) { void* m = g_00338f1c_1->m; fn_002e2744(m, k); fn_002e2738(m, k); fn_002eefb0(m); } else { fn_00027848(g_00338f1c_0->m, k, 0, 1, 1); void* m = g_00338f1c_1->m; fn_002e26a8(m, k); fn_002ef054(m, k); } return 1; }
}
