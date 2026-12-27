extern "C" void stub_any();
#include "wkc2.h"
typedef unsigned long long u64;
static inline int sc3(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc4(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
extern "C" int fn_00b5a280(void*, void*, void*, void*); extern void* gc __asm__("lbl_01550c04");
struct T_00aeccfc { int x[8]; u32 m; int y; u32 c; volatile u8 b; };
void f_00aeccfc(T_00aeccfc* t, void* a, void* b, void* c) { sc4(t->m, 0, 102); while (t->b) sc4(t->c, 0, 107); sc3(t->m, 104); sc4(t->m, 0, 102); fn_00b5a280(gc, a, b, c); sc3(t->m, 104); }
// as ._Z10f_00aeccfcP10T_00aeccfcPvS1_S1_ 00aeccfc
