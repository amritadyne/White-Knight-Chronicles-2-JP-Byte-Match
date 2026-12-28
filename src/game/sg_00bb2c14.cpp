#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb2c14_00bb2c14 { int k; Lk_00bb2c14_00bb2c14(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb2c14_00bb2c14() { fn_00b975e8(k); } };
struct Fc_00bb2c14_00bb2c14 { virtual ~Fc_00bb2c14_00bb2c14() {} u32 m_r; Fc_00bb2c14_00bb2c14(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb2c14_00bb2c14 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb2c14_00bb2c14* dec() { Lk_00bb2c14_00bb2c14 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb2c14_00bb2c14 : Fc_00bb2c14_00bb2c14 { Fc_00bb2c14_00bb2c14** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb2c14_00bb2c14(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb2c14_00bb2c14(); static Li_00bb2c14_00bb2c14* init() __asm__("fn_00bb204c"); static void add(Li_00bb2c14_00bb2c14* t, Fc_00bb2c14_00bb2c14* f, sz id); };
struct Lc_00bb2c14_00bb2c14 { Li_00bb2c14_00bb2c14* p; Lc_00bb2c14_00bb2c14() __asm__("fn_00bb2374"); Lc_00bb2c14_00bb2c14(const Lc_00bb2c14_00bb2c14& o); ~Lc_00bb2c14_00bb2c14() __asm__("fn_0102b6a4"); static Lc_00bb2c14_00bb2c14 global(const Lc_00bb2c14_00bb2c14& l); };
struct Lv_00bb2c14_00bb2c14 { u32 z[21]; }; extern "C" Lv_00bb2c14_00bb2c14* fn_00bbe51c();
struct Lf_00bb2c14_00bb2c14 { Lk_00bb2c14_00bb2c14 l; Lv_00bb2c14_00bb2c14 v; Ss o, n; Lf_00bb2c14_00bb2c14(const char* q); };
Lf_00bb2c14_00bb2c14::Lf_00bb2c14_00bb2c14(const char* q) : l(0), v(*fn_00bbe51c()) { o.asni(fn_00bbece4(63, 0)); const char* r = 0; if (q != 0) r = fn_00bbece4(63, q); n.asng(r != 0 ? r : "*"); }
// as ._ZN20Lf_00bb2c14_00bb2c14C1EPKc 00bb2c14
