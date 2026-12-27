#include "wkc2.h"
extern "C" void stub_any();
extern "C" { static __attribute__((noinline)) void stub_fn_00b2ebd4(void* e, u32 a, u32 b, u32 c) { __asm__ volatile ("" : : "r"(e), "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
static inline void CK(u8 b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct E_00b2ee00 { int x[8]; int u; int y[6]; }; struct G_00b2ee00 { int z; E_00b2ee00 e[32]; }; static inline E_00b2ee00* bb(E_00b2ee00* p, u8 i) { return p + i; } static inline E_00b2ee00* b2(int* p, u8 i) { return (E_00b2ee00*)(1 + p) + i; } static inline E_00b2ee00* b3(s8 p, u8 i) { return (E_00b2ee00*)(p + i * sizeof(E_00b2ee00)); } 
G_00b2ee00 g_01550498_;

void f_00b2ee00(u32 a, u32 i, u32 m, u32 n) { CK(i <= 31); E_00b2ee00* e = g_01550498_.e + i; CK(0 == e->u); CK(n == 0 || (0xfffff & n) == 0); CK(!(3 == m && n != 0)); stub_fn_00b2ebd4(e, a << 20, m, n); }
// as ._Z10f_00b2ee00jjjj 00b2ee00
