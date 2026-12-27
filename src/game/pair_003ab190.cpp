#include "wkc2.h"
#include "wkc2.h"
union T8 { u64 q; u8 c[8]; }; struct G { u64 z; T8 t; }; extern const G g_011b4cf8;
extern "C" { static u8 __attribute__((noinline)) stub_00396bb4(void* p0, u8 p1, int p2, void* p3) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_003ab0e8(void* p0, u8 p1, int p2, void* p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } }
extern "C" void fn_003ab190(void* s, void* x) { T8 t = g_011b4cf8.t; for (int i = 0; i < 8; i++) { u8 k = t.c[i]; if (stub_00396bb4(s, k, 1, x)) stub_003ab0e8(s, k, 1, x); stub_00396bb4(s, k, 2, x); } }
