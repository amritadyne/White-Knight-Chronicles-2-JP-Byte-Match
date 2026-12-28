#include "wkc2.h"
struct T2 { u32 a, b; T2(u32 x, u32 y) : a(x), b(y) {} }; struct S { u32 z; u8 k; char p[7]; u32 a; char q[16]; u32 b; }; extern "C" { u32 fn_00570210(T2*, u8); void fn_0057028c(T2*, u8, u32); } extern "C" static u32 __attribute__((noinline)) stub_0055e574(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00564c08(S* s) { T2 t(s->a, s->b); u8 k = s->k; u32 a = fn_00570210(&t, k); u32 b = stub_0055e574(s); s64 d = b - a; if (!a || d > 1999) fn_0057028c(&t, k, b); }
}
