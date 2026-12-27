#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern const char g_011c4aa8[], g_011c4ac0[];
extern "C" { static void __attribute__((noinline)) stub_0011860c(S* p0, const char* p1, u32 p2, int p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } }
extern "C" void fn_0011884c(S* s, int f, u32 k) { E* e = stub_000f9420(s, 28); if (!e) return; if (f) { e->st = 3; return; } if (k == 4506) stub_0011860c(s, g_011c4ac0, 4506, 0, 0); else stub_0011860c(s, g_011c4aa8, k, 0, 0); e->st = 32; }
