// flags: -O2
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void* fn_00bc00b0() throw(); void fn_00bb0bc8(void*) throw(); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb71ec { int k; Lk_00bb71ec(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb71ec() { fn_00b975e8(k); } };
struct Fc_00bb71ec { virtual ~Fc_00bb71ec() {} u32 m_r; Fc_00bb71ec(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb71ec l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb71ec* dec() { Lk_00bb71ec l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb71ec : Fc_00bb71ec { Fc_00bb71ec** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb71ec(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb71ec(); static Li_00bb71ec* init() __asm__("fn_00bb204c"); static void add(Li_00bb71ec* t, Fc_00bb71ec* f, sz id); };
struct Lc_00bb71ec { Li_00bb71ec* p; Lc_00bb71ec() __asm__("fn_00bb2374"); Lc_00bb71ec(const Lc_00bb71ec& o); ~Lc_00bb71ec() __asm__("fn_0102b6a4"); static Lc_00bb71ec global(const Lc_00bb71ec& l); };
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_00bb71ec(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_00bb71ec(const Ss& s, const char* q) { return cr_00bb71ec(s, 0, s.m_n, q, fn_00b93984(q)); }
struct Lf_00bb71ec { Lk_00bb71ec l; u32 z[21]; Ss o, n; static Lf_00bb71ec* add(Lf_00bb71ec* t, int c, const char* q); };
Lf_00bb71ec* Lf_00bb71ec::add(Lf_00bb71ec* t, int c, const char* q) { const char* r = 0; if (!(q[0] == '*' && q[1] == 0)) { if (c == 0) r = fn_00bbece4(63, 0); else if (c == 63) r = fn_00bbece4(63, q); else { int i = 1; lp: if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q); if (++i <= 6) goto lp; r = fn_00bbece4(63, q); } } if (r == 0) t->n.assign("*"); else if (cq_00bb71ec(t->n, "*") != 0) t->n.assign(r); return t; }
