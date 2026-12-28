#include "wkc2.h"
struct V2 { vector float a, b, c, d; }; struct F4 { u32 t[4]; }; struct Ar { const char* s; int n; int t; void* v; }; extern "C" { extern const char g_00900d58_0[]; extern u32 g_00900d58_1[]; extern Ar g_00900d58_2; void fn_00bc8890(void*, const char*); int fn_00bc8710(const char*); void fn_00bc8780(void*, const char*, Ar*, int, int, int, int, int); } extern "C" static const char* __attribute__((noinline)) stub_008f5b1c(void* p0, u32 p1) { const char* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_00900d58(void* s, void* o) { Ar l[2]; char m[64] __attribute__((aligned(16))) = {0}; fn_00bc8890(&m, g_00900d58_0); const char* p = stub_008f5b1c(s, g_00900d58_1[13]); l[0].v = 0; l[0].s = p; l[0].n = p ? fn_00bc8710(p) : 0; l[0].t = 2; l[0].v = &m; l[1] = g_00900d58_2; fn_00bc8780(o, stub_008f5b1c(s, g_00900d58_1[11]), l, 0, 0, 123, 125, 58); }
}
