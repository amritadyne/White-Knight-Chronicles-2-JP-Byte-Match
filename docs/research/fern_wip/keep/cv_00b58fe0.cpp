#include "wkc2.h"
struct Do { char z[16]; void* m_16; }; struct Dv { char z[92]; char* m_92; };
extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(Dv*, void*); void fn_00b8313c(char*); void fn_00b2decc(Do*); void fn_00b2df78(Do*); }
struct Rp { Do* p; Rp& operator=(const Rp& o) { if (this == &o) return *this; if (p) { fn_00b2decc(p); p = 0; } if (o.p) fn_00b2df78(o.p); p = o.p; return *this; } };
struct Tt { u32 m_0; Dv* m_4; char z[24]; Rp m_32; };
void f(const Tt* t_c, const Rp& r) { Tt* t = (Tt*)t_c; Dv* d = t->m_4; void* q = 0; if (r.p) fn_00b84d8c(r.p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); t->m_32 = r; }
// as ._Z1fP2TtRK2Rp 00b58fe0
