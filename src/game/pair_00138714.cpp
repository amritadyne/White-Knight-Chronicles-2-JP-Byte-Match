#include "wkc2.h"
#include "wkc2.h"
static inline void lsleep(u64 us) { register u64 a asm("3") = us; register u64 n asm("11") = 141; asm volatile("sc" : "+r"(a), "+r"(n) : : "0","4","5","6","7","8","9","10","12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); }
struct S { char p0[85848]; u8 end; };
struct G { int z; S* s; u64 mx; }; extern G g_014c7440; extern u8 g_0152df6c, g_0152df6d; extern "C" void fn_0105b1a8(u64);
extern "C" { static void __attribute__((noinline)) stub_001365a8(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_00138714() { do { if (g_0152df6c && g_0152df6d) stub_001365a8(g_014c7440.s); lsleep(33000); } while (!g_014c7440.s->end); fn_0105b1a8(0); }
