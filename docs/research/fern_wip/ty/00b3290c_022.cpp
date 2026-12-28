// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
extern "C" void* fn_00bc80a0(void*, int, u32); extern const char lbl_01333580[]; extern const char lbl_0000d510[];
struct Jb { u64 m_0; u16 m_8, m_10; u32 m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32, m_36; u64 m_40; u64 m_48, m_56, m_64, m_72, m_80; };
void f(Jb* p, u32 a, u32 b) { fn_00bc80a0(p, 0, 256); p->m_0 = (u32)lbl_01333580; p->m_8 = ((u32)lbl_0000d510 + 15) >> 4; p->m_10 = 16; p->m_48 = (64ull << 32) | b; p->m_56 = (15232ull << 32) | a; p->m_28 = 2816; p->m_16 = 1; p->m_20 = 128; p->m_36 = 0; p->m_30 = 0; p->m_12 = 0; }
// as ._Z1fP2Jbjj 00b3290c
