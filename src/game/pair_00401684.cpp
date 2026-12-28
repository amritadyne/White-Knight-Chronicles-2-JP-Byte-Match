#include "wkc2.h"
struct E { u32 a, b; char p[480]; u8 n; }; extern "C" static u32 __attribute__((noinline)) stub_003f9d04(void* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_003fb5e8(void* p0, u32 p1, void* p2, u32 p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
extern "C" static u32 __attribute__((noinline)) stub_004015ec(void* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_003f9d84(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00401684(void* s, u32 a, void* b, u32 n) { u32 e = stub_003f9d04(s, a); if (!e) e = stub_003f9d84(s); if (!e) return; u32 k = ((E*)e)->n + n; if (k > 24) k = 24; stub_003fb5e8(s, e, b, k); ((E*)e)->a = a; ((E*)e)->b = stub_004015ec(s, a); ((E*)e)->n = k; }
}
