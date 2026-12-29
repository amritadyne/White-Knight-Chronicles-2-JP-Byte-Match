#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
static inline void slp(u64 us) { register unsigned long long sc3 __asm__("3") = us; register unsigned long long sc11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(sc3), "+r"(sc11) : : "r0","r12","lr","ctr","xer","cr0","cr1","cr5","cr6","cr7","memory"); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0011d378(u32 a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" { char* fn_00bc31f0(char*, const char*); int fn_00bc5600(void*, void*, void*); int fn_00bc5610(int); void fn_0011d5f0(); }
struct A { char p[21]; char n[17]; }; struct S { char p[20385]; s8 k20385; char p1[766]; char k21152[20]; char k21172[22188]; u8 k43360, k43361; };
extern "C" void fn_00124db8(S* s) { if (s->k43361 == 1) { if (s->k43360) { A a = {{0}}; fn_00bc31f0(a.n, s->k21152); s->k20385 = -1; stub_0011d378((u32)s); if (!fn_00bc5600(&a, (void*)fn_0011d5f0, s->k21172)) { int i = 0; while (s->k20385 != -1) { if (fn_00bc5610(0)) break; slp(20000); if (i++ == 99) break; } } } s->k21152[0] = 0; s->k43361 = 0; } }