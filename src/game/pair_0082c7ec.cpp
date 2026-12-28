#include "wkc2.h"
struct R { u32 a, b; u16 c, d, e, f; }; extern "C" void fn_00bc8380(void*, void*, R); extern "C" static int __attribute__((noinline)) stub_008271f8(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u16 __attribute__((noinline)) stub_00827308(int p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u16 __attribute__((noinline)) stub_00827330(int p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" static inline R mk(u32 a, u16 c, u16 d) { R r; r.b = 0; r.c = c; r.a = a; r.e = 32; r.f = 32; r.d = d; return r; } void fn_0082c7ec(void* s, void* k, u32 a, int c) { int f = stub_008271f8(c); u16 w = stub_00827308(f); u16 h = stub_00827330(f); R r = { a, 0, w, h, 32, 32 }; fn_00bc8380(s, k, r); }
}
