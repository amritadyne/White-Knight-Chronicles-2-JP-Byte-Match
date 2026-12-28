#include "wkc2.h"
struct C2 { u32 a, b; }; struct R { char p[196]; void* m; }; extern "C" { extern R* g_003379b0_0; int fn_0003f9e4(C2*); void fn_00bc6970(void*, u16, bool); void fn_00bc6980(void*, u16, bool); }
extern "C" {
extern "C" int fn_003379b0(C2* s) { void* m = g_003379b0_0->m; int k = fn_0003f9e4(s++); int a = fn_0003f9e4(s++); int b = fn_0003f9e4(s); switch (k) { case 0: fn_00bc6970(m, a, b != 0); break; case 1: fn_00bc6980(m, a, b != 0); break; } return 1; }
}
