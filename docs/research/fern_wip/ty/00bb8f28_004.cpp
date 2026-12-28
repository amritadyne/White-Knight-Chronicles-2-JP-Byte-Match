// flags: -O2
#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb8f28 { int k; Lk_00bb8f28(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb8f28() { fn_00b975e8(k); } };
struct Fc_00bb8f28 { virtual ~Fc_00bb8f28() {} u32 m_r; Fc_00bb8f28(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb8f28 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb8f28* dec() { Lk_00bb8f28 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb8f28 : Fc_00bb8f28 { Fc_00bb8f28** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb8f28(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb8f28(); static Li_00bb8f28* init() __asm__("fn_00bb204c"); Li_00bb8f28(const Li_00bb8f28& r); static void add(Li_00bb8f28* t, Fc_00bb8f28* f, sz id); };
struct Lc_00bb8f28 { Li_00bb8f28* p; Lc_00bb8f28() __asm__("fn_00bb2374"); Lc_00bb8f28(const Lc_00bb8f28& o); ~Lc_00bb8f28() __asm__("fn_0102b6a4"); static Lc_00bb8f28 global(const Lc_00bb8f28& l); };
extern "C" void fn_00b900b0(void (*)()) throw(); extern "C" void* fn_00ba0ff8(sz) throw();
namespace std { struct bad_alloc : exception { bad_alloc() throw() {} virtual ~bad_alloc() throw(); virtual const char* what() const throw(); }; }
static inline void nm_00bb8f28() { static const std::bad_alloc nomem; throw nomem; }
extern Li_00bb8f28* g_01552cc4; struct Lf_00bb8f28 { u32 z[36]; Lf_00bb8f28(const char* q) __asm__("fn_00bb247c"); ~Lf_00bb8f28() __asm__("fn_00bb0f00"); }; extern "C" void fn_00bb75f4(Lf_00bb8f28&, int, Li_00bb8f28*, const Lc_00bb8f28*);
static inline void cs_00bb8f28(Ss* t, const Ss& s) { u32 k = s.size(); if (t != &s) { if (t->grow(k)) { memcpy(t->my(), s.my(), k); t->eos(k); } } }
Li_00bb8f28::Li_00bb8f28(const Li_00bb8f28& r) : Fc_00bb8f28(1), m_v(0), m_n(r.m_n), m_c(r.m_c), m_x(r.m_x), m_nm(r.m_nm, Ss::Cpy()) { if (&r == g_01552cc4) { Lf_00bb8f28 i("C"); fn_00bb75f4(i, 63, this, 0); } else { Lk_00bb8f28 l(0); if (0 < m_n) { m_v = (Fc_00bb8f28**)fn_00ba0ff8(m_n * 4); if (m_v == 0) nm_00bb8f28(); for (sz n = m_n; 0 < n; ) { --n; Fc_00bb8f28* f = r.m_v[n]; m_v[n] = f; if (f != 0) f->inc(); } } } }
