#include "wkc2.h"
struct N6; struct N4; struct Hd; struct Bd { char z[16]; u32 m_16, m_20, m_24, m_28; u32 m_32; N4* m_36; u32 m_40, m_44, m_48; u32 m_52; N6* m_56; }; struct N6 { const char* a; u32 b, c, d, e; N6* n; }; struct Hd { u32 z; int n; N6* h; }; extern "C" { u32 fn_00b63da8(const char*); }
template<class T> static inline T* at(Bd* p) { T* r = 0; u32 e = p->m_48 + sizeof(T); if (p->m_44 > e) { r = (T*)(p->m_48 + p->m_40); p->m_48 = e; } return r; }
static inline Hd* hd(Bd* p) { return (Hd*)p->m_52; }
void f(Bd* p, const char* n) { N6* i = at<N6>(p); i->a = 0; i->b = 0; i->c = 0; i->d = 0; i->e = 0; i->n = 0; i->a = (__typeof__(i->a))fn_00b63da8(n); if (hd(p)->h == 0) hd(p)->h = i; else p->m_56->n = i; p->m_56 = i; hd(p)->n++; }
// as ._Z1fP2BdPKc 00b5d024
