// flags: -O2
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb204c { int k; Lk_00bb204c(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb204c() { fn_00b975e8(k); } };
struct Fc_00bb204c { virtual ~Fc_00bb204c() {} u32 m_r; Fc_00bb204c(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb204c l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb204c* dec() { Lk_00bb204c l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb204c : Fc_00bb204c { Fc_00bb204c** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb204c(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb204c(); static Li_00bb204c* init() __asm__("fn_00bb204c"); static Li_00bb204c* ini(); static void add(Li_00bb204c* t, Fc_00bb204c* f, sz id); };
struct Lc_00bb204c { Li_00bb204c* p; Lc_00bb204c() __asm__("fn_00bb2374"); Lc_00bb204c(Li_00bb204c* q) : p(q) {} ~Lc_00bb204c() __asm__("fn_0102b6a4"); static Lc_00bb204c global(const Lc_00bb204c& l); };
extern "C" void fn_00bb0bc8(void*);
struct Gs_00bb204c { u32 z[4]; Lc_00bb204c cl; Li_00bb204c* cp; }; extern Gs_00bb204c g_01552cc0; inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
static inline Li_00bb204c* mk_00bb204c() { return new Li_00bb204c; } static inline void sg_00bb204c(Li_00bb204c* p) { fn_00bb0bc8(p); } static inline Li_00bb204c* gg_00bb204c() { return (Li_00bb204c*)fn_00bc00b0(); }
Li_00bb204c* Li_00bb204c::ini() { Li_00bb204c* p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { Lk_00bb204c l(0); p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { Li_00bb204c* q = new Li_00bb204c; p = q; fn_00bb0bc8(p); p->m_c = 63; p->m_nm.assign("C"); g_01552cc0.cp = p; g_01552cc0.cp->inc(); new (&g_01552cc0.cl) Lc_00bb204c(g_01552cc0.cp); } } return p; }
