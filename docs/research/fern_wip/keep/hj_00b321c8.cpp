#include "wkc2.h"
struct Bk { void* m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24; void* m_28; void* m_32; u32 m_36, m_40, m_44;  }; struct Po { u32 m_0, m_4; void* m_8; u32 m_12, m_16, m_20; Bk* m_24; Bk* m_28; }; extern "C" void* fn_00bcdc60(u32);
static inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
void f(Po* p, void* a, u32 n, u32 c, u32 d) { Bk* b = (Bk*)fn_00bcdc60(48); b->m_4 = 0; b->m_8 = 0; b->m_12 = 0; b->m_16 = 0; b->m_20 = 0; b->m_24 = 0; b->m_36 = 0; b->m_40 = 0; b->m_44 = 0; b->m_0 = 0; p->m_12 = n; p->m_0 = d; p->m_4 = c; b->m_28 = a; b->m_32 = (char*)a + n; p->m_28 = b; p->m_8 = a; p->m_24 = b; }
// as ._Z1fP2PoPvjjj 00b321c8
