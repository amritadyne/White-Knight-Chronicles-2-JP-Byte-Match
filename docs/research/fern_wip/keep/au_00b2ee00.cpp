extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { static __attribute__((noinline)) void fn_00b2ebd4(void* e, u32 a, u32 b, u32 c) { __asm__ volatile ("" : : "r"(e), "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
static inline void CK(bool b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; static inline E* bb(E* p, u32 i) { return p + i; } static inline E* b2(int* p, u32 i) { return (E*)(p + 1) + i; } static inline E* b3(u32 p, u32 i) { return (E*)(p + i * sizeof(E)); } extern G g __asm__("lbl_G");
void f(u32 a, u32 i, u32 m, u32 n) { CK(i <= 31); E* e = b2(&g.z, i); CK(e->u == 0); CK(n == 0 || (n & 0xfffff) == 0); CK(!(m == 3 && n != 0)); fn_00b2ebd4(e, a << 20, m, n); }
// as ._Z1fjjjj 00b2ee00
