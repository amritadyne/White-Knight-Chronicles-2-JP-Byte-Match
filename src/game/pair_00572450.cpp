#include "wkc2.h"
struct S; extern "C" static u32 __attribute__((noinline)) stub_0057014c(S* p0, u8 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_005721c8(S* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static bool __attribute__((noinline)) stub_005723a0(S* p0, u8 p1, u32 p2) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" u32 fn_00572450(S* s, u8 k) { u32 r = 0; u32 h = stub_005721c8(s, stub_0057014c(s, k)); if (k) { u16 c = h >> 16; do { c++; r = ((u32)c << 16) | k; } while (!stub_005723a0(s, k, r)); } return r; }
}
