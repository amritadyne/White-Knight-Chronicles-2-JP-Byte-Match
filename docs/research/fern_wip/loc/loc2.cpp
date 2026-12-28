#define GS_AI inline __attribute__((always_inline))
#define GS_LIB
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc { int k; Lk_loc(int i) : k(i) { fn_00b97664(i); } ~Lk_loc() { fn_00b975e8(k); } };
struct Fc_loc { virtual ~Fc_loc() {} u32 m_r; Fc_loc(u32 r = 0) : m_r(r) {} void inc() { Lk_loc l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc* dec() { Lk_loc l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_loc : Fc_loc { Fc_loc** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc(bool x = false) ; virtual ~Li_loc(); static Li_loc* init() __asm__("stub_00bb204c"); static void add(Li_loc* t, Fc_loc* f, sz id); };
struct Lc_loc { Li_loc* p; Lc_loc() __asm__("fn_00bb2374"); Lc_loc(Li_loc* q) : p(q) {} static Lc_loc empty(); ~Lc_loc() __asm__("fn_0102b6a4"); static Lc_loc global(const Lc_loc& l); };
extern "C" { static Li_loc* __attribute__((noinline)) stub_00bb204c() { Li_loc* p = (Li_loc*)fn_00bc00b0(); __asm__ volatile ("" : : "r"(p)); return p; } }
Li_loc::Li_loc(bool x) : Fc_loc(1), m_v(0), m_n(0), m_c(0), m_x(x), m_nm("*") {}
Lc_loc Lc_loc::empty() { stub_00bb204c(); return Lc_loc(new Li_loc(true)); }
// as ._ZN6Li_locC1Eb 00bb1704
// as ._ZN6Lc_loc5emptyEv 00bb22b8
