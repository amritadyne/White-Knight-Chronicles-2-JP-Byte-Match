#include "wkc2.h"
struct Bk_00b321c8 { void* m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24; char* m_28; char* m_32; u32 m_36, m_40, m_44;  }; struct Po_00b321c8 { u32 m_0, m_4; char* m_8; u32 m_12, m_16, m_20; void* m_24; void* m_28; }; extern "C" void* fn_00bcdc60(u32);
void f_00b321c8(Po_00b321c8* p, char* a, u32 n, u32 c, u32 d) { Bk_00b321c8* b = (Bk_00b321c8*)fn_00bcdc60(48); b->m_4 = 0; b->m_8 = 0; b->m_12 = 0; b->m_16 = 0; b->m_20 = 0; b->m_24 = 0; b->m_36 = 0; b->m_40 = 0; b->m_44 = 0; b->m_0 = 0; p->m_12 = n; p->m_0 = d; p->m_4 = c; p->m_24 = b; b->m_28 = a; b->m_32 = a + n; p->m_28 = b; p->m_8 = a; }
// as ._Z10f_00b321c8P11Po_00b321c8Pcjjj 00b321c8
