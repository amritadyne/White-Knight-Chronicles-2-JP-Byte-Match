extern "C" void stub_any();
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc1(u64 a1, int k) { register u64 p1 __asm__("3") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" volatile u32* fn_0105ad88(u8);
struct T { char x[40]; u32 n; };
void f(T* t) { while (*fn_0105ad88(68) < t->n) sc1(30, 141); }
// as ._Z1fP1T 00b7a740
