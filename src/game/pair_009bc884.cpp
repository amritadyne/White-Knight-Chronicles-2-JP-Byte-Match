#include "wkc2.h"
#include "wkc2.h"
extern volatile bool g_0152df57, g_0152df58, g_0152df55, g_0152df56; static inline void slp(u64 t) { register u64 a __asm__("3") = t; register u64 n __asm__("11") = 141; __asm__ volatile("sc" : "+r"(a), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
extern "C" void fn_009bc884() { if (g_0152df57) { g_0152df58 = 1; while (g_0152df57) slp(1000); g_0152df58 = 0; } if (g_0152df55) { g_0152df56 = 1; while (g_0152df55) slp(1000); g_0152df56 = 0; } }
