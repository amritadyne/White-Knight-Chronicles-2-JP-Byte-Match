#include "wkc2.h"
struct Do_00b58fe0 { char z[16]; void* m_16; }; struct Dv_00b58fe0 { char z[92]; char* m_92; };
extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(Dv_00b58fe0*, void*); void fn_00b8313c(char*); void fn_00b2decc(Do_00b58fe0*); void fn_00b2df78(Do_00b58fe0*); }
struct Rp_00b58fe0 { Do_00b58fe0* p; Rp_00b58fe0& operator=(const Rp_00b58fe0& o) { if (this == &o) return *this; if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); return *this; } };
struct Tt_00b58fe0 { u32 m_0; Dv_00b58fe0* m_4; char z[24]; Rp_00b58fe0 m_32; };
void f_00b58fe0(const Tt_00b58fe0* t_c, const Rp_00b58fe0& r) { Tt_00b58fe0* t = (Tt_00b58fe0*)t_c; Dv_00b58fe0* d = t->m_4; void* q = 0; if (r.p) fn_00b84d8c(r.p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); t->m_32 = r; }
// as ._Z10f_00b58fe0PK11Tt_00b58fe0RK11Rp_00b58fe0 00b58fe0
