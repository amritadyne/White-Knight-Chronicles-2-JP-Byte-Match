#include "wkc2.h"
struct N6_00b5d024; struct N4_00b5d024; struct Hd_00b5d024; struct Bd_00b5d024 { char z[16]; u32 m_16, m_20, m_24, m_28; u32 m_32; N4_00b5d024* m_36; u32 m_40, m_44, m_48; u32 m_52; N6_00b5d024* m_56; }; struct N6_00b5d024 { const char* a; u32 b, c, d, e; N6_00b5d024* n; }; struct Hd_00b5d024 { u32 z; int n; N6_00b5d024* h; }; extern "C" { u32 fn_00b63da8(const char*); }
template<class T_00b5d024> static inline T_00b5d024* at(Bd_00b5d024* p) { T_00b5d024* r = 0; u32 e = p->m_48 + sizeof(T_00b5d024); if (p->m_44 > e) { r = (T_00b5d024*)(p->m_48 + p->m_40); p->m_48 = e; } return r; }
static inline Hd_00b5d024* hd(Bd_00b5d024* p) { return (Hd_00b5d024*)p->m_52; }
void f_00b5d024(Bd_00b5d024* p, const char* n) { N6_00b5d024* i = at<N6_00b5d024>(p); i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0; i->n = 0; i->a = (__typeof__(i->a))fn_00b63da8(n); if (hd(p)->h == 0) hd(p)->h = i; else p->m_56->n = i; p->m_56 = i; hd(p)->n++; }
// as ._Z10f_00b5d024P11Bd_00b5d024PKc 00b5d024
