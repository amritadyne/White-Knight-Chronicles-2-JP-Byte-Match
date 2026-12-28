#include "wkc2.h"
struct S { char p[2012]; u32 a:30; u32 f:1; u32 b:1; }; extern "C" void* fn_00bc5110(void*); extern "C" static void* __attribute__((noinline)) stub_000f3cc0(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_000f3f6c(S* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_000f57f0(S* s) { if (!stub_000f3cc0(s)) return 1; if (!(*(u32*)&((char*)s)[2012] & 2)) return 1; s->f = 0; void* p = fn_00bc5110(stub_000f3cc0(s)); if (!p) return 1; stub_000f3f6c(s, p, 4312); return 0; }
}
