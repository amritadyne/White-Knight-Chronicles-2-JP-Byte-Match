#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64;
static inline int sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
extern "C" { void* fn_00bc80a0(void*, int, unsigned long); s64 fn_0105b0a8(); }
struct Sd { u32 m_0; s64 __attribute__((packed)) m_4; u64 __attribute__((packed)) m_12; u64 __attribute__((packed)) m_20; char z[228]; };
static void __attribute__((noinline)) stub_00a405f8(void*, u32) { __asm__ volatile ("" : : : "memory"); }
void f(u32 s) { u32 t[64]; fn_00bc80a0(((char*)t), 0, 256); *(s64*)&t[1] = fn_0105b0a8(); sy2(145, (u32)&t[3], (u32)&t[5]); stub_00a405f8(t, 64); t[0] = s; }
// as ._Z1fj 00a4087c
