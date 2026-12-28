// The C++ library's locale objects: one original file (00bb1704-00bb2374).
#define GS_AI inline __attribute__((always_inline))
#define GS_LIB
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_lc2 { int k; Lk_lc2(int i) : k(i) { fn_00b97664(i); } ~Lk_lc2() { fn_00b975e8(k); } };
struct Fc_lc2 { virtual ~Fc_lc2() {} u32 m_r; Fc_lc2(u32 r = 0) : m_r(r) {} void inc() { Lk_lc2 l(0); if (m_r < (u32)-1) ++m_r; } Fc_lc2* dec() { Lk_lc2 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_lc2 : Fc_lc2 { Fc_lc2** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_lc2(bool x = false) ; virtual ~Li_lc2(); static Li_lc2* init() __asm__("stub_00bb204c"); static void add(Li_lc2* t, Fc_lc2* f, sz id); };
struct Lc_lc2 { Li_lc2* p; Lc_lc2() __asm__("fn_00bb2374"); Lc_lc2(Li_lc2* q) : p(q) {} static Lc_lc2 empty(); ~Lc_lc2() __asm__("fn_0102b6a4"); static Lc_lc2 global(const Lc_lc2& l); };
extern "C" { static Li_lc2* __attribute__((noinline)) stub_00bb204c() { Li_lc2* p = (Li_lc2*)fn_00bc00b0(); __asm__ volatile ("" : : "r"(p)); return p; } }
Li_lc2::Li_lc2(bool x) : Fc_lc2(1), m_v(0), m_n(0), m_c(0), m_x(x), m_nm("*") {}
Lc_lc2 Lc_lc2::empty() { stub_00bb204c(); return Lc_lc2(new Li_lc2(true)); }
