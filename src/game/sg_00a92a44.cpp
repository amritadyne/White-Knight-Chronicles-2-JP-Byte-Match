#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64;
static inline int sy2(u32 k, u64 a, u64 b) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
struct Sp_00a92a44 { int m_0; char a[380]; int m_384; char b[124]; char m_512[4096]; void* m_4608; int x; s64 m_4616; void* m_4624; char c[108]; }; extern int g_0141b690_[]; extern "C" { void fn_0105afe8(); int fn_00aa5b28(const char*, ...); void fn_010594c8(void*); void fn_01059288(void*, int); void bc80a0_(void*, int, int) __asm__("memset"); }
Sp_00a92a44 g_01537780_;
extern "C" { static void __attribute__((noinline)) stub_00a9259c(void*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a92a44() { if (g_01537780_.m_384) { void* s = g_01537780_.m_512; if (g_01537780_.m_0 == (int)s) { if (g_0141b690_[0] & 4) fn_00aa5b28(" terminate SPURS\n"); stub_00a9259c(s); fn_010594c8(s); g_01537780_.m_0 = 0; } __builtin_memset(&g_01537780_.m_384, 0, 4352); } }
// as ._Z10f_00a92a44v 00a92a44
