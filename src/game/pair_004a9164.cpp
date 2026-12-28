#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { u32 a0; void* a4; };
 extern char g_004a9164_0[]; extern char g_004a9164_1[];
extern "C" {
int fn_0037a360(u32); void* fn_0037a39c(u32, int); void* fn_00031c3c(u32, int, int, int); void fn_000430e4(void*); void fn_00041c84(void*, void*); void fn_00042dd8(void*, u32, int); void fn_00042d9c(void*);
static int __attribute__((noinline)) stub_004a8fa0(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_004a9164(S* s, void* a1, void* a2, u32 a3) { int t0; char* t2; char* t3;  char l[3792] __attribute__((aligned(8))); if (a1 != 0) { if (a2 != 0) { if (a3 == 0) { return 0; } t0 = (int)(fn_0037a360((u32)(a1))); if ((t0 & 0xff) == 0) { return 0; } stub_004a8fa0(s); s->a4 = (void*)(a1); t2 = (char*)(fn_0037a39c((u32)(a1), 0)); if (t2 == 0) { return 0; } t3 = (char*)(fn_00031c3c((u32)(t2), 8, 16, 0)); s->a0 = (u32)(t3); if (t3 != 0) { FIELD(u32, t3, 0) = 0; FIELD(u32, t3, 4) = 0; } FIELD(void*, g_004a9164_0, 0) = s; fn_000430e4((void*)(&l)); fn_00041c84((void*)(&l), (void*)(g_004a9164_1)); fn_00042dd8((void*)(&l), (u32)(a2), (int)(a3)); fn_00042d9c((void*)(&l)); FIELD(u32, g_004a9164_0, 0) = 0; return 1; } } return 0;  }
}
