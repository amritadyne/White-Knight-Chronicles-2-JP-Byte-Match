#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb6fc0_00bb6fc0 { int k; Lk_00bb6fc0_00bb6fc0(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb6fc0_00bb6fc0() { fn_00b975e8(k); } };
struct Fc_00bb6fc0_00bb6fc0 { virtual ~Fc_00bb6fc0_00bb6fc0() {} u32 m_r; Fc_00bb6fc0_00bb6fc0(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb6fc0_00bb6fc0 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb6fc0_00bb6fc0* dec() { Lk_00bb6fc0_00bb6fc0 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb6fc0_00bb6fc0 : Fc_00bb6fc0_00bb6fc0 { Fc_00bb6fc0_00bb6fc0** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb6fc0_00bb6fc0(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb6fc0_00bb6fc0(); static Li_00bb6fc0_00bb6fc0* init() __asm__("fn_00bb204c"); static void add(Li_00bb6fc0_00bb6fc0* t, Fc_00bb6fc0_00bb6fc0* f, sz id); };
struct Lc_00bb6fc0_00bb6fc0 { Li_00bb6fc0_00bb6fc0* p; Lc_00bb6fc0_00bb6fc0() __asm__("fn_00bb2374"); Lc_00bb6fc0_00bb6fc0(const Lc_00bb6fc0_00bb6fc0& o); ~Lc_00bb6fc0_00bb6fc0() __asm__("fn_0102b6a4"); static Lc_00bb6fc0_00bb6fc0 global(const Lc_00bb6fc0_00bb6fc0& l); };
Lc_00bb6fc0_00bb6fc0 Lc_00bb6fc0_00bb6fc0::global(const Lc_00bb6fc0_00bb6fc0& l) { Lc_00bb6fc0_00bb6fc0 old; { Lk_00bb6fc0_00bb6fc0 k(0); Li_00bb6fc0_00bb6fc0* q = (Li_00bb6fc0_00bb6fc0*)fn_00bc00b0(); if (l.p != q) { delete q->dec(); fn_00bb0bc8(q = l.p); q->inc(); int c = q->m_c & 63; if (c == 63) fn_00bbece4(63, q->m_nm.my()); else { int i = 1; lp: if (i <= 6) { if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q->m_nm.my()); ++i; goto lp; } } } } return old; }
// as ._ZN20Lc_00bb6fc0_00bb6fc06globalERKS_ 00bb6fc0
