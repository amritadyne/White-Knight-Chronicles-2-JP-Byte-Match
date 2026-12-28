#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc2 { int k; Lk_loc2(int i) : k(i) { fn_00b97664(i); } ~Lk_loc2() { fn_00b975e8(k); } };
struct Fc_loc2 { virtual ~Fc_loc2() {} u32 m_r; Fc_loc2(u32 r = 0) : m_r(r) {} void inc() { Lk_loc2 l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc2* dec() { Lk_loc2 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_loc2 : Fc_loc2 { Fc_loc2** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc2(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_loc2(); static Li_loc2* init() __asm__("fn_00bb204c"); static void add(Li_loc2* t, Fc_loc2* f, sz id); };
struct Lc_loc2 { Li_loc2* p; Lc_loc2() __asm__("fn_00bb2374"); Lc_loc2(const char* q, int c); ~Lc_loc2() __asm__("fn_0102b6a4"); static Lc_loc2 global(const Lc_loc2& l); };
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_loc2(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_loc2(const Ss& s, const char* q) { return cr_loc2(s, 0, s.m_n, q, fn_00b93984(q)); }
struct Lf_loc2 { u32 z[29]; u32 nm[7]; const Ss& n() const { return *(const Ss*)nm; } inline Lf_loc2(int c, const char* q); ~Lf_loc2() __asm__("fn_00bb0f00"); Ss name() const { return n(); } Ss name2() const { return Ss(n(), Ss::Tdy()); } }; 
extern "C" { void ex_00bb8614(...);
static void __attribute__((noinline)) stub_00bb75f4(Lf_loc2& i, int c, Li_loc2* p, const Lc_loc2* l) { ex_00bb8614(&i, c, p, l); }
static void __attribute__((noinline)) stub_00bb7f28(Lf_loc2* t, int c, const char* q) { ex_00bb8614(t, c, q, 1); } }

inline Lf_loc2::Lf_loc2(int c, const char* q) { stub_00bb7f28(this, c, q); }
struct ex_loc2 { ex_loc2() throw() {} ex_loc2(const ex_loc2&) throw() {} virtual ~ex_loc2() throw(); virtual const char* what() const throw(); };
struct re_loc2 : ex_loc2 { Ss s; explicit re_loc2(const Ss& m) : ex_loc2(), s(m, Ss::Asn()) {} virtual ~re_loc2() throw(); virtual const char* what() const throw(); };
struct St_loc2 : Ss { St_loc2(const char* q) : Ss(q) {} ~St_loc2() { for (int i = 0; i < 2; ++i) ; } };
struct Lc3_loc2 { Li_loc2* p; Lc3_loc2(const char* q, int c); };
Lc_loc2::Lc_loc2(const char* q, int c) : p(new Li_loc2) { try { Li_loc2::init(); Lf_loc2 i(c, q); if (cq_loc2(i.name(), "*") == 0) throw re_loc2(St_loc2("bad locale name")); stub_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }
Lc3_loc2::Lc3_loc2(const char* q, int c) : p(new Li_loc2) { try { Li_loc2::init(); Lf_loc2 i(c, q); if (cq_loc2(i.name2(), "*") == 0) throw re_loc2(St_loc2("bad locale name")); stub_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }

// as ._ZN7Lc_loc2C1EPKci 00bb8614
// as ._ZN8Lc3_loc2C1EPKci 00bb8a9c
