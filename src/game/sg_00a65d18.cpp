#include "wkc2.h"
struct Hd_00a65d18 { int z; int m_4; int y[2]; u32 m_16; }; struct Cb_00a65d18 { Hd_00a65d18* m_0; void* m_4; };
extern "C" void* fn_00bc8580(void*, const void*, u32);
int f_00a65d18(const Cb_00a65d18* c, void* d, u32 n) { if (!c || !d || !c->m_0 || !c->m_4 || !c->m_0->m_16) { bad_: return -21; } if (c->m_0->m_4 == 11) { if (c->m_0->m_16 > n) goto bad_; } else if (c->m_0->m_16 != n) goto bad_; fn_00bc8580(d, c->m_4, n); return 0; }
// as ._Z10f_00a65d18PK11Cb_00a65d18Pvj 00a65d18
