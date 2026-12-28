#include "wkc2.h"
struct Q { char p[284]; void* a; char q[32]; void* b; }; struct R { u32 z[2]; Q* q; }; struct GG { char p[108]; R* r; }; struct S { char p[272]; u32 a:23; u32 f:1; u32 b:8; }; extern "C" { extern GG* g_0012f3ac_0; void fn_003e299c(void*, int); void fn_003e2a8c(void*, int); void fn_003e2ae8(void*, int); void fn_003e2b20(void*, int); void fn_003e2b90(void*, int); void fn_003e2b58(void*, int); void fn_003e2bc8(void*, int); void fn_003e2e04(void*, const void*); void fn_003f50c4(void*); extern char g_0012f3ac_1[]; } struct F { char p[272]; u32 a:22; bool g:1; bool f:1; u32 b:8; };
extern "C" {
extern "C" void fn_0012f3ac(F* s) { Q* q = g_0012f3ac_0->r->q; void* b = q->b; void* a = q->a; fn_003e299c(b, 0); fn_003e2a8c(b, 0); fn_003e2ae8(b, 0); fn_003e2b20(b, 0); fn_003e2b90(b, 0); fn_003e2b58(b, 0); fn_003e2bc8(b, 0); fn_003e2e04(b, g_0012f3ac_1); fn_003f50c4(a); u32* p = (u32*)((char*)s + 272); *p &= ~264; *p &= ~528; }
}
