#include "wkc2.h"
#include "wkc2.h"
struct S { u32 a; }; struct T { int n; u32 v[192]; u32* at() { return v; } }; extern "C" { static int __attribute__((noinline)) stub_00559934(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } int fn_005604ec(void*, u16, u32*); void* fn_00562e6c(u32, int); u32 fn_0059a0f4(u32*); void fn_00bc2f30(void*, int, u32); extern char g_01502c68[]; }
extern "C" int fn_00559a5c(S* s) { void* h = fn_00562e6c(s->a, 0); u32* v = (u32*)(g_01502c68 + 4); fn_00bc2f30(v, 0, 768); int n = fn_005604ec(h, stub_00559934(s), v); u32* p = v; for (int i = 0; i != n; i++) { u32 k = fn_0059a0f4(p); p++; if (k == 0x26009117) return 1; } return 0; }
