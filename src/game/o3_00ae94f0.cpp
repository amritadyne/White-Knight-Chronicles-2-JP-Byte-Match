extern "C" void stub_any();
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
struct At_00ae94f0 { u32 pr, rc, ps, ad; u64 key; int fl; int pad; char nm[8]; };
struct T_00ae94f0 { u32 id; };
void f_00ae94f0(T_00ae94f0* t) { At_00ae94f0 a; a.pr = 2; a.rc = 32; a.ps = 512; a.ad = 8192; a.key = 0; a.fl = 0; a.nm[0] = 0; sc4((u64)&t->id, (u64)(u32)&a, 100); }
// as ._Z10f_00ae94f0P10T_00ae94f0 00ae94f0
