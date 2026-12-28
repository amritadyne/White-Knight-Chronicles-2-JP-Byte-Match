// flags: -O2
#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb8a9c { int k; Lk_00bb8a9c(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb8a9c() { fn_00b975e8(k); } };
struct Fc_00bb8a9c { virtual ~Fc_00bb8a9c() {} u32 m_r; Fc_00bb8a9c(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb8a9c l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb8a9c* dec() { Lk_00bb8a9c l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb8a9c : Fc_00bb8a9c { Fc_00bb8a9c** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb8a9c(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb8a9c(); static Li_00bb8a9c* init() __asm__("fn_00bb204c"); static void add(Li_00bb8a9c* t, Fc_00bb8a9c* f, sz id); };
struct Lc_00bb8a9c { Li_00bb8a9c* p; Lc_00bb8a9c() __asm__("fn_00bb2374"); Lc_00bb8a9c(const char* q, int c); ~Lc_00bb8a9c() __asm__("fn_0102b6a4"); static Lc_00bb8a9c global(const Lc_00bb8a9c& l); };
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_00bb8a9c(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_00bb8a9c(const Ss& s, const char* q) { return cr_00bb8a9c(s, 0, s.m_n, q, fn_00b93984(q)); }
struct Lf_00bb8a9c { u32 z[29]; Ss n; Lf_00bb8a9c(int c, const char* q) __asm__("fn_00bb7f28"); ~Lf_00bb8a9c() __asm__("fn_00bb0f00"); Ss name() const { return n; } }; extern "C" void fn_00bb75f4(Lf_00bb8a9c&, int, Li_00bb8a9c*, const Lc_00bb8a9c*);
Lc_00bb8a9c::Lc_00bb8a9c(const char* q, int c) : p(new Li_00bb8a9c) { Li_00bb8a9c::init(); try { Lf_00bb8a9c i(c, q); if (cq_00bb8a9c(i.name(), "*") == 0) throw std::runtime_error("bad locale name"); fn_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }
