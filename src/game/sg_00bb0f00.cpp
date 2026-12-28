#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void* fn_00bc00b0() throw(); void fn_00bb0bc8(void*) throw(); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb0f00_00bb0f00 { int k; Lk_00bb0f00_00bb0f00(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb0f00_00bb0f00() { fn_00b975e8(k); } };
struct Fc_00bb0f00_00bb0f00 { virtual ~Fc_00bb0f00_00bb0f00() {} u32 m_r; Fc_00bb0f00_00bb0f00(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb0f00_00bb0f00 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb0f00_00bb0f00* dec() { Lk_00bb0f00_00bb0f00 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb0f00_00bb0f00 : Fc_00bb0f00_00bb0f00 { Fc_00bb0f00_00bb0f00** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb0f00_00bb0f00(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb0f00_00bb0f00(); static Li_00bb0f00_00bb0f00* init() __asm__("fn_00bb204c"); static void add(Li_00bb0f00_00bb0f00* t, Fc_00bb0f00_00bb0f00* f, sz id); };
struct Lc_00bb0f00_00bb0f00 { Li_00bb0f00_00bb0f00* p; Lc_00bb0f00_00bb0f00() __asm__("fn_00bb2374"); Lc_00bb0f00_00bb0f00(const Lc_00bb0f00_00bb0f00& o); ~Lc_00bb0f00_00bb0f00() __asm__("fn_0102b6a4"); static Lc_00bb0f00_00bb0f00 global(const Lc_00bb0f00_00bb0f00& l); };
struct Lf_00bb0f00_00bb0f00 { Lk_00bb0f00_00bb0f00 l; u32 z[21]; Ss o, n; ~Lf_00bb0f00_00bb0f00(); };
static inline void dt_00bb0f00(Lf_00bb0f00_00bb0f00* t) { if (0 < t->o.size()) fn_00bbece4(63, t->o.my()); }
Lf_00bb0f00_00bb0f00::~Lf_00bb0f00_00bb0f00() { if (0 < o.size()) fn_00bbece4(63, o.my()); }
// as ._ZN20Lf_00bb0f00_00bb0f00D1Ev 00bb0f00
