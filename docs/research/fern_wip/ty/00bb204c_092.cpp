// flags: -O2
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); }
struct Lk_00bb204c { int k; Lk_00bb204c(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb204c() { fn_00b975e8(k); } };
void* operator new(__SIZE_TYPE__) __asm__("fn_00bb3234"); inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
struct Fc_00bb204c { virtual ~Fc_00bb204c(); u32 m_r; void inc() { Lk_00bb204c l(0); if (m_r < (u32)-1) ++m_r; } };
struct Li_00bb204c : Fc_00bb204c { void** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb204c(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb204c(); };
struct Lc_00bb204c { Li_00bb204c* p; Lc_00bb204c(Li_00bb204c* q) : p(q) {} };
struct Gs_00bb204c { u32 z[4]; Lc_00bb204c cl; Li_00bb204c* cp; }; extern Gs_00bb204c g_01552cc0;
Li_00bb204c* f_00bb204c() { Li_00bb204c* p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { Lk_00bb204c l(0); p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { p = new Li_00bb204c; fn_00bb0bc8(p); p->m_c = 63; p->m_nm.assign("C"); g_01552cc0.cp = p; g_01552cc0.cp->inc(); new (&g_01552cc0.cl) Lc_00bb204c(g_01552cc0.cp); } } return p; }
