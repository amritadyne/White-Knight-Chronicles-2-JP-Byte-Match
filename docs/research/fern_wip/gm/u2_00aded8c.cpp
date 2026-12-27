#include "wkc2.h"
typedef long long s64; struct Th { char z[8]; const char* m_8; char y[20]; s64 m_32; }; extern "C" { const char* fn_00bcdd90(int); void fn_00adea8c(const char*, ...); }
static inline int jn(s64 a, s64* b) { register s64 r3 __asm__("3") = a; register s64* r4 __asm__("4") = b; register u32 r11 __asm__("11") = 44; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r11) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }
void f(Th* p) { if (__builtin_expect(p->m_32 != 0, 1)) { s64 v = 0; int r = jn(p->m_32, &v); if (__builtin_expect(r != 0, 0)) fn_00adea8c("sys_ppu_thread_join failed for thread '%s': %d (%s)\n", p->m_8, r, fn_00bcdd90(r)); else p->m_32 = 0; } }
// as ._Z1fP2Th 00aded8c
