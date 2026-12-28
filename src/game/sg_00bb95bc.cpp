// The C++ library's locale(const locale&, const char*, int), both constructor copies.
#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*); void fn_00ba0fcc(void*); void* fn_00ba0f5c(void*, sz); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc3 { int k; Lk_loc3(int i) : k(i) { fn_00b97664(i); } ~Lk_loc3() { fn_00b975e8(k); } };
struct Fc_loc3 { virtual ~Fc_loc3() {} u32 m_r; Fc_loc3(u32 r = 0) : m_r(r) {} void inc() { Lk_loc3 l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc3* dec() { Lk_loc3 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct stub_00bb8f28 : Fc_loc3 { stub_00bb8f28(const stub_00bb8f28& r); Fc_loc3** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; stub_00bb8f28(bool x = false) __asm__("fn_00bb1704"); virtual ~stub_00bb8f28(); static stub_00bb8f28* init() __asm__("fn_00bb204c"); static void add(stub_00bb8f28* t, Fc_loc3* f, sz id); };
struct Lc_loc3 { stub_00bb8f28* p; Lc_loc3() __asm__("fn_00bb2374"); Lc_loc3(const Lc_loc3& a, const char* q, int c); ~Lc_loc3() __asm__("fn_0102b6a4"); static Lc_loc3 global(const Lc_loc3& l); };
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_loc3(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_loc3(const Ss& s, const char* q) { return cr_loc3(s, 0, s.m_n, q, fn_00b93984(q)); }
struct stub_00bb7f28 { u32 z[29]; Ss n; stub_00bb7f28(int c, const char* q); ~stub_00bb7f28() __asm__("fn_00bb0f00"); Ss name() const { return n; } Ss name3() const { return Ss(n, Ss::Tdi()); } Ss name2() const { return Ss(n, Ss::Tdy()); } }; 
extern "C" { void ex_00bb95bc(...);
static void __attribute__((noinline)) stub_00bb71ec(stub_00bb7f28* t, int c, const char* q) { ex_00bb95bc(t, c, q, 2); }
static void __attribute__((noinline)) stub_00bb75f4(stub_00bb7f28& i, int c, stub_00bb8f28* p, const Lc_loc3* l) { ex_00bb95bc(&i, c, p, l); }
}
__attribute__((noinline)) stub_00bb7f28::stub_00bb7f28(int c, const char* q) { ex_00bb95bc(this, c, q, 1); }
struct ex_loc3 { ex_loc3() throw() {} ex_loc3(const ex_loc3&) throw() {} virtual ~ex_loc3() throw(); virtual const char* what() const throw(); };
struct re_loc3 : ex_loc3 { Ss s; explicit re_loc3(const Ss& m) : ex_loc3(), s(m, Ss::Asn()) {} virtual ~re_loc3() throw(); virtual const char* what() const throw(); };
__attribute__((noinline)) stub_00bb8f28::stub_00bb8f28(const stub_00bb8f28& r) { ex_00bb95bc(this, &r, 3); }
struct St_loc3 : Ss { St_loc3(const char* q) : Ss(q) {} ~St_loc3() { for (int i = 0; i < 2; ++i) ; } };
struct Lc3_loc3 { stub_00bb8f28* p; Lc3_loc3(const Lc_loc3& a, const char* q, int c); };
Lc_loc3::Lc_loc3(const Lc_loc3& a, const char* q, int c) : p(new stub_00bb8f28(*a.p)) { try { stub_00bb7f28 i(a.p->m_c, a.p->m_nm.my()); int h = cq_loc3(i.name(), "*"); stub_00bb71ec(&i, c, q); if (h != 0 && cq_loc3(i.name2(), "*") == 0) throw re_loc3(St_loc3("bad locale name")); stub_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }
extern int zq0; extern int zq1; extern int zq2; extern int zq3; extern int zq4; extern int zq5; extern int zq6; extern int zq7; extern int zq8; extern int zq9; extern int zq10; extern int zq11; extern int zq12; extern int zq13; extern int zq14; extern int zq15; extern int zq16; extern int zq17; extern int zq18; extern int zq19; extern int zq20; extern int zq21; extern int zq22; extern int zq23; extern int zq24; extern int zq25; extern int zq26; extern int zq27; extern int zq28; extern int zq29; extern int zq30; extern int zq31; extern int zq32; extern int zq33; extern int zq34; extern int zq35; extern int zq36; extern int zq37; extern int zq38; extern int zq39; extern int zq40; extern int zq41; extern int zq42; extern int zq43; extern int zq44; extern int zq45; extern int zq46; extern int zq47; extern int zq48; extern int zq49; extern int zq50; extern int zq51; extern int zq52; extern int zq53; extern int zq54; extern int zq55; extern int zq56; extern int zq57; extern int zq58; extern int zq59;
Lc3_loc3::Lc3_loc3(const Lc_loc3& a, const char* q, int c) : p(new stub_00bb8f28(*a.p)) { try { stub_00bb7f28 i(a.p->m_c, a.p->m_nm.my()); int h = cq_loc3(i.name3(), "*"); stub_00bb71ec(&i, c, q); if (h != 0 && cq_loc3(i.name2(), "*") == 0) throw re_loc3(St_loc3("bad locale name")); stub_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }
