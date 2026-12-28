#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc { int k; Lk_loc(int i) : k(i) { fn_00b97664(i); } ~Lk_loc() { fn_00b975e8(k); } };
struct Fc_loc { virtual ~Fc_loc() {} u32 m_r; Fc_loc(u32 r = 0) : m_r(r) {} void inc() { Lk_loc l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc* dec() { Lk_loc l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_loc : Fc_loc { Fc_loc** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_loc(); static Li_loc* init() __asm__("fn_00bb204c"); Li_loc(const Li_loc& r); static void add(Li_loc* t, Fc_loc* f, sz id); };
struct Lc_loc { Li_loc* p; Lc_loc() __asm__("fn_00bb2374"); Lc_loc(const Lc_loc& o); ~Lc_loc() __asm__("fn_0102b6a4"); static Lc_loc global(const Lc_loc& l); };
extern "C" void fn_00b900b0(void (*)()) throw(); extern "C" void* fn_00ba0ff8(sz) throw();
namespace std { struct bad_alloc : exception { bad_alloc() throw() {} virtual ~bad_alloc() throw(); virtual const char* what() const throw(); }; }
static inline void nm2_loc() { static const std::bad_alloc nomem; throw nomem; }
static inline void nm_loc() { static const std::bad_alloc nomem; throw nomem; }
extern Li_loc* g_01552cc4; struct Lf_loc { u32 z[36]; Lf_loc(const char* q) __asm__("fn_00bb247c"); ~Lf_loc() __asm__("fn_00bb0f00"); }; extern "C" void fn_00bbacec(Lf_loc&, int, Li_loc*, const Lc_loc*);
extern "C" { static void __attribute__((noinline)) stub_00bb75f4(Lf_loc& i, int c, Li_loc* p, const Lc_loc* l) { fn_00bbacec(i, c, p, l); } }
static inline void cs_loc(Ss* t, const Ss& s) { u32 k = s.size(); if (t != &s) { if (t->grow(k)) { memcpy(t->my(), s.my(), k); t->eos(k); } } }
void Li_loc::add(Li_loc* t, Fc_loc* f, sz id) { Lk_loc l(0); if (t->m_n <= id) { sz n = id + 1; if (n < 40) n = 40; Fc_loc** v = (Fc_loc**)fn_00ba0f5c(t->m_v, n * 4); if (v == 0) nm_loc(); t->m_v = v; for (; t->m_n < n; ++t->m_n) t->m_v[t->m_n] = 0; } f->inc(); if (t->m_v[id] != 0) delete t->m_v[id]->dec(); t->m_v[id] = f; }
Li_loc::Li_loc(const Li_loc& r) : Fc_loc(1), m_v(0), m_n(r.m_n), m_c(r.m_c), m_x(r.m_x), m_nm(r.m_nm, Ss::Cpy()) { if (&r == g_01552cc4) { Lf_loc i("C"); stub_00bb75f4(i, 63, this, 0); } else { Lk_loc l(0); if (0 < m_n) { m_v = (Fc_loc**)fn_00ba0ff8(m_n * 4); if (m_v == 0) nm2_loc(); for (sz n = m_n; 0 < n; ) { --n; Fc_loc* f = r.m_v[n]; m_v[n] = f; if (f != 0) f->inc(); } } } }
// as ._ZN6Li_loc3addEPS_P6Fc_locj 00bb6d64
// as ._ZN6Li_locC1ERKS_ 00bb8f28
