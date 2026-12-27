#include "wkc2.h"
#include "wkc2.h"
struct S { u32 a; }; extern "C" { int fn_005604ec(void*, u16, u32*); void* fn_00562e6c(u32, int); u32 fn_0059a0f4(u32*); u16 fn_0059a250(u32*); u16 fn_0059a314(u32*); float fn_0059f9e8(u32*); u8 fn_0059ab2c(u32*); void fn_00bc2f30(void*, int, u32); extern char g_01502c68[]; }
extern "C" { static int __attribute__((noinline)) stub_00559934(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" float fn_0055a564(S* s) { void* h = fn_00562e6c(s->a, 0); u32* v = (u32*)(g_01502c68 + 4); fn_00bc2f30(v, 0, 768); int n = fn_005604ec(h, stub_00559934(s), v); u32* p = v; for (int i = 0; i != n; i++) { u32* q = &v[i]; if (fn_0059a0f4(q) == 0x48f27919 && fn_0059a250(q) == fn_0059a314(q)) return fn_0059f9e8(q); } return 0.0f; }
