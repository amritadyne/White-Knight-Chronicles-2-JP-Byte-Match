#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { int fn_000c09dc(S*, u16, u32, int, int, int); void fn_000c07d4(S*, u16, u32, int, int); }
extern int g_014a6300; extern "C" void fn_004196c0(int);
extern "C" { static void __attribute__((noinline)) stub_0010312c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_000f9b84(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_001035c8(S* s, int k) { E* e = stub_000f9420(s, 17); if (e) { if (1 == k) { fn_000c09dc(s, e->b, e->a, 1, 0, 5); fn_004196c0(1); } else { fn_000c09dc(s, e->b, e->a, 1, 0, 5); if (!g_014a6300) g_014a6300 = 4302; stub_0010312c(s); return; } } stub_000f9b84(s); }
