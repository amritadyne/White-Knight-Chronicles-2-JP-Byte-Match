#include "wkc2.h"
struct Mt_00a40bac { u8 m_0; int m_4; u32 m_8; int m_12; u32* m_16; };
extern "C" u32  fn_00a40f50(u32*);
extern "C" u32  fn_00a40d94(Mt_00a40bac*);
u32 f_00a40bac(Mt_00a40bac* m, int* o) { if (!m || m->m_0 != 1) return 2; u32 me; u32 r = fn_00a40f50(&me); if (r) return r; if (m->m_4 && m->m_8 == me) m->m_4++; else { r = fn_00a40d94(m); if (r) return r; r = fn_00a40f50(&m->m_8); if (r) return r; m->m_4++; } if (o) *o = m->m_4; return r; }
// as ._Z10f_00a40bacP11Mt_00a40bacPi 00a40bac
