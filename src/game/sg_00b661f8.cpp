#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct M44_00b661f8 { V4 a, b, c, d; M44_00b661f8& operator=(const M44_00b661f8& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };
template <class T_00b661f8> struct Vc_00b661f8 { u32 c, n; T_00b661f8* d; T_00b661f8* begin() { return d; } T_00b661f8* end() { return d + n; } u32 size() { return n; } T_00b661f8* end2() { return begin() + size(); } };
struct Bn_00b661f8 { char z[32]; M44_00b661f8 m; }; struct En_00b661f8 { Bn_00b661f8* p; u32 i; }; struct Tb_00b661f8 { char z[20]; M44_00b661f8* m_20; }; struct Tt_00b661f8 { u32 z[2]; Tb_00b661f8* m_8; u32 y; Vc_00b661f8<En_00b661f8> m_16; };
void f_00b661f8(Tt_00b661f8* t) { En_00b661f8* e = t->m_16.begin(); En_00b661f8* n = t->m_16.end(); for (; e != n; ++e) e->p->m = t->m_8->m_20[e->i]; }
// as ._Z10f_00b661f8P11Tt_00b661f8 00b661f8
