#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb09e8_00bb09e8 { int k; Lk_00bb09e8_00bb09e8(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb09e8_00bb09e8() { fn_00b975e8(k); } };
struct Fc_00bb09e8_00bb09e8 { virtual ~Fc_00bb09e8_00bb09e8() {} u32 m_r; Fc_00bb09e8_00bb09e8(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb09e8_00bb09e8 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb09e8_00bb09e8* dec() { Lk_00bb09e8_00bb09e8 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb09e8_00bb09e8 : Fc_00bb09e8_00bb09e8 { Fc_00bb09e8_00bb09e8** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb09e8_00bb09e8(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb09e8_00bb09e8(); static Li_00bb09e8_00bb09e8* init() __asm__("fn_00bb204c"); static void add(Li_00bb09e8_00bb09e8* t, Fc_00bb09e8_00bb09e8* f, sz id); };
struct Lc_00bb09e8_00bb09e8 { Li_00bb09e8_00bb09e8* p; Lc_00bb09e8_00bb09e8() __asm__("fn_00bb2374"); Lc_00bb09e8_00bb09e8(const Lc_00bb09e8_00bb09e8& o); ~Lc_00bb09e8_00bb09e8() ; static Lc_00bb09e8_00bb09e8 global(const Lc_00bb09e8_00bb09e8& l); };
Lc_00bb09e8_00bb09e8::~Lc_00bb09e8_00bb09e8() { if (p != 0) delete p->dec(); }
// as ._ZN20Lc_00bb09e8_00bb09e8D1Ev 00bb09e8
