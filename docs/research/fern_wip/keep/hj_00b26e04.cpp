#include "wkc2.h"
#define TRAP __asm__ volatile ("tw 31,1,1")
struct Bk { u8 a[2]; u8 m_2; u8 m_3; char z[12]; u32 m_16; };
static void __attribute__((noinline)) stub_00b26bd0(void*, int, void*, void*) { __asm__ volatile ("" : : : "memory"); }
void f(Bk* p, u32 q, void* e, void* d) { void* s = (void*)(q + p->m_16); switch (p->m_2) { case 12: case 17: stub_00b26bd0(d, 1, s, e); break; case 9: case 18: stub_00b26bd0(d, 2, s, e); break; case 5: stub_00b26bd0(d, 3, s, e); break; default: TRAP; break; } }
// as ._Z1fP2BkjPvS1_ 00b26e04
