#include "wkc2.h"
struct E12 { u32 m_0; int m_4; u8 m_8; }; struct Pk { int m_0; u32 m_4, m_8, m_12; u8 m_16; }; extern "C" void fn_00b32aec(Pk*, int); 
static void __attribute__((noinline)) stub_00b32aec(Pk*, u32) { __asm__ volatile ("" : : : "memory"); }
void f(Pk* p, u32 a, u32 b, u32 n, u32 c) { p->m_16 = 0; p->m_0 = n; p->m_4 = a; p->m_8 = a; p->m_12 = b; u32 d = a + ((n * 12 + 127) & ~127); u32 q = d; for (u32 i = 0; i < n; i++) { E12* e = &((E12*)a)[i]; e->m_0 = q; e->m_4 = 0; e->m_8 = 0; q += b; } if (a + c < b * (n - 1) + (d + b)) { __asm__ volatile ("tw 31,1,1"); } stub_00b32aec(p, n); }
// as ._Z1fP2Pkjjjj 00b34024
