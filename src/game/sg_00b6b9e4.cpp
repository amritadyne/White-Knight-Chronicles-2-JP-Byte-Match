#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in_00b6b9e4 the original
struct Nd_00b6b9e4 { u32 m_0; u32 m_4; u16* m_8, m_12; }; struct Tr_00b6b9e4 { u32 z[4]; ua m_16; u32 m_20, m_24; u32 m_28; ua m_32; Nd_00b6b9e4* m_36; char* m_40; char* al(u32 n) { if (!m_40) m_40 = (char*)m_16; char* p = (char*)(((u32)m_40 + 15) & ~15); m_40 = n + p; return p; } };
void f_00b6b9e4(Tr_00b6b9e4* t) { Nd_00b6b9e4* p = (Nd_00b6b9e4*)t->al(sizeof(Nd_00b6b9e4)); p->m_8 = (u16*)t->m_32; t->m_36 = p; p->m_0 = t->m_28; p->m_4 = (u32)t->al(t->m_32 * 4 + 5); }
// as ._Z10f_00b6b9e4P11Tr_00b6b9e4 00b6b9e4
