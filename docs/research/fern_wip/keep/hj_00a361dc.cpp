#include "wkc2.h"
struct Ps { char z[1032]; int m_1032; int y; int m_1040; char y2[264]; Ps* m_1308; }; struct Gx { char z[4232]; Ps* m_4232; }; extern "C" { extern Gx* g_014313c0_; Ps* fn_00a355c8(int); }
u32 f(Ps** o) { u32 r = 3; if (o) { r = 20; Ps* p = fn_00a355c8(1312); *o = p; if (p) { p->m_1308 = g_014313c0_->m_4232; g_014313c0_->m_4232 = *o; (*o)->m_1040 = 0; (*o)->m_1032 = 0; r = 0; } } return r; }
// as ._Z1fPP2Ps 00a361dc
