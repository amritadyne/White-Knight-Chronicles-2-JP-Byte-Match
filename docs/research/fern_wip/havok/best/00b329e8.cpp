#include "wkc2.h"
struct M8 { char z[44]; u32 m_44; char y[12]; int m_60; long long m_64; int x; int m_76; }; extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0"); struct D8 { char z[88]; };
void f(M8* p) { memset(p, 255, 88); p->m_44 = 0x80000000; p->m_60 = 0; p->m_64 = 0; p->m_76 = 0; }
// as ._Z1fP2M8 00b329e8
