#define GS_LIB
#define GS_AI inline __attribute__((always_inline))
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb247c_00bb247c { int k; Lk_00bb247c_00bb247c(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb247c_00bb247c() { fn_00b975e8(k); } };
struct Fc_00bb247c_00bb247c { virtual ~Fc_00bb247c_00bb247c() {} u32 m_r; Fc_00bb247c_00bb247c(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb247c_00bb247c l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb247c_00bb247c* dec() { Lk_00bb247c_00bb247c l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb247c_00bb247c : Fc_00bb247c_00bb247c { Fc_00bb247c_00bb247c** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb247c_00bb247c(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb247c_00bb247c(); static Li_00bb247c_00bb247c* init() __asm__("fn_00bb204c"); static void add(Li_00bb247c_00bb247c* t, Fc_00bb247c_00bb247c* f, sz id); };
struct Lc_00bb247c_00bb247c { Li_00bb247c_00bb247c* p; Lc_00bb247c_00bb247c() __asm__("fn_00bb2374"); Lc_00bb247c_00bb247c(const Lc_00bb247c_00bb247c& o); ~Lc_00bb247c_00bb247c() __asm__("fn_0102b6a4"); static Lc_00bb247c_00bb247c global(const Lc_00bb247c_00bb247c& l); };
struct Lv_00bb247c_00bb247c { u32 z[21]; }; extern "C" Lv_00bb247c_00bb247c* fn_00bbe51c();
struct Lf_00bb247c_00bb247c { Lk_00bb247c_00bb247c l; Lv_00bb247c_00bb247c v; Ss o, n; Lf_00bb247c_00bb247c(const char* q); };
Lf_00bb247c_00bb247c::Lf_00bb247c_00bb247c(const char* q) : l(0), v(*fn_00bbe51c()) { o.asni(fn_00bbece4(63, 0)); const char* r = 0; if (q != 0) r = fn_00bbece4(63, q); n.asni(r != 0 ? r : "*"); }
// as ._ZN20Lf_00bb247c_00bb247cC1EPKc 00bb247c
