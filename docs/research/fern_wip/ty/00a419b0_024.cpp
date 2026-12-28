// flags: -O2
#include "wkc2.h"
struct Al { u32 m_0; u32 m_4, m_8, m_12, m_16; int m_20, m_24; };
bool f(Al* p, u32* o) { u32 h__ = (u32)p; if (((Al*)h__)->m_0 != 0xabcdbcba) { ((Al*)h__)->m_24 = 5; return false; } if (((Al*)h__)->m_24) { ((Al*)h__)->m_24 = 0; return false; } if (((Al*)h__)->m_8 >= ((Al*)h__)->m_12 && ((Al*)h__)->m_12 && o) { *o = ((Al*)h__)->m_12 - ((Al*)h__)->m_4; return true; } p->m_24 = 2; return false; }
// as ._Z1fP2AlPj 00a419b0
