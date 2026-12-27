#include "wkc2.h"
struct Bd_00b5ce1c { char z[16]; u32 m_16, m_20, m_24, m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56; }; struct It_00b5ce1c { u32 a; void* b; u32 c; }; extern "C" { u32 fn_00b63da8(const char*); }
static inline u32 al(Bd_00b5ce1c* p, u32 n) { u32 r = 0; u32 e = p->m_48 + n; if (p->m_44 > e) { r = p->m_48 + p->m_40; p->m_48 = e; } return r; }
static inline void* a2(Bd_00b5ce1c* p, u32 n) { void* r = 0; u32 e = p->m_48 + n; if (e < p->m_44) { r = (void*)(p->m_48 + p->m_40); p->m_48 = e; } return r; }
static inline void* a3(Bd_00b5ce1c* p, u32 n) { void* r = 0; u32 e = p->m_48 + n; if (e < p->m_44) { r = (char*)p->m_40 + p->m_48; p->m_48 = e; } return r; }
void f_00b5ce1c(Bd_00b5ce1c* p, const char* n, u32 k, u32 v) { It_00b5ce1c* i = (It_00b5ce1c*)al(p, 12); i->a = (__typeof__(i->a))fn_00b63da8(n); i->b = (__typeof__(i->b))k; i->c = (__typeof__(i->c))v; p->m_20++; }
// as ._Z10f_00b5ce1cP11Bd_00b5ce1cPKcjj 00b5ce1c
