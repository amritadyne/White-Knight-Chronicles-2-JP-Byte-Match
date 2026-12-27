#include "wkc2.h"
struct Ps { char z[1032]; int m_1032; int y; int m_1040; char y2[264]; Ps* m_1308; }; struct Gx { char z[4232]; Ps* m_4232; }; extern "C" { extern Gx* g_014313c0_[]; Ps* fn_00a355c8(int); }
u32 f(Ps** o) { if (!o) return 3; *o = fn_00a355c8(1312); if (!*o) return 20; (*o)->m_1308 = g_014313c0_[0]->m_4232; g_014313c0_[0]->m_4232 = *o; (*o)->m_1032 = 0; (*o)->m_1040 = 0; return 0; }
// as ._Z1fPP2Ps 00a361dc
