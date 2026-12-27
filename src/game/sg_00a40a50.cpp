#include "wkc2.h"
struct Mx_00a40a50 { u8 m_0; int m_4; int m_8; }; extern "C" u32 fn_00a40f50(int*);
extern "C" u32 fn_00a40e04(Mx_00a40a50*, u8*);
u32 f_00a40a50(Mx_00a40a50* m, int* o) { u8 b = 0; if (!m || m->m_0 != 1 || !o) return 2; *o = 0; int id; u32 r = fn_00a40f50(&id); if (r) return r; if (m->m_4 && m->m_8 == id) { m->m_4++; *o = m->m_4; return r; } u32 e = fn_00a40e04(m, &b); if (e) return e; if (b == 1) { e = fn_00a40f50(&m->m_8); if (e) return e; m->m_4++; *o = m->m_4; } return r; }
// as ._Z10f_00a40a50P11Mx_00a40a50Pi 00a40a50
