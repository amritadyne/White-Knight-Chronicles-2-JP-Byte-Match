#include "wkc2.h"
struct Bs_00a4ef04 { void* m_0; int m_4; int z[14]; int m_64, m_68; };
extern "C" { static u32 __attribute__((noinline)) stub_00a4e8ac(void*, void*, void*, Bs_00a4ef04*, void*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a4ef04(void* a, void* b, void* c, void* p, int n, void* e) { Bs_00a4ef04 s; if (p) { s.m_0 = p; s.m_4 = n; s.m_64 = n; s.m_68 = 1; } else { if (n) return 2; s.m_68 = 0; s.m_64 = 0; } return stub_00a4e8ac(a, b, c, &s, e); }
// as ._Z10f_00a4ef04PvS_S_S_iS_ 00a4ef04
