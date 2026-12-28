// flags: -O2
#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb8614 { int k; Lk_00bb8614(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb8614() { fn_00b975e8(k); } };
struct Fc_00bb8614 { virtual ~Fc_00bb8614() {} u32 m_r; Fc_00bb8614(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb8614 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb8614* dec() { Lk_00bb8614 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb8614 : Fc_00bb8614 { Fc_00bb8614** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb8614(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb8614(); static Li_00bb8614* init() __asm__("fn_00bb204c"); static void add(Li_00bb8614* t, Fc_00bb8614* f, sz id); };
struct Lc_00bb8614 { Li_00bb8614* p; Lc_00bb8614() __asm__("fn_00bb2374"); Lc_00bb8614(const char* q, int c); ~Lc_00bb8614() __asm__("fn_0102b6a4"); static Lc_00bb8614 global(const Lc_00bb8614& l); };
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_00bb8614(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_00bb8614(const Ss& s, const char* q) { return cr_00bb8614(s, 0, s.m_n, q, fn_00b93984(q)); }
struct Lf_00bb8614 { u32 z[29]; Ss n; Lf_00bb8614(int c, const char* q) __asm__("fn_00bb7f28"); ~Lf_00bb8614() __asm__("fn_00bb0f00"); Ss name() const { return n; } }; extern "C" void fn_00bb75f4(Lf_00bb8614&, int, Li_00bb8614*, const Lc_00bb8614*);
struct ex_00bb8614 { ex_00bb8614() throw() {} ex_00bb8614(const ex_00bb8614&) throw() {} virtual ~ex_00bb8614() throw(); virtual const char* what() const throw(); };
struct re_00bb8614 : ex_00bb8614 { Ss s; explicit re_00bb8614(const Ss& m) : ex_00bb8614(), s(m, Ss::Inl()) {} virtual ~re_00bb8614() throw(); virtual const char* what() const throw(); };
Lc_00bb8614::Lc_00bb8614(const char* q, int c) : p(new Li_00bb8614) { try { Li_00bb8614::init(); Lf_00bb8614 i(c, q); if (cq_00bb8614(i.name(), "*") == 0) throw re_00bb8614("bad locale name"); fn_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }
