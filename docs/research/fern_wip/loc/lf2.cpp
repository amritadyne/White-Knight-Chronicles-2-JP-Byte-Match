#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc4 { int k; Lk_loc4(int i) : k(i) { fn_00b97664(i); } ~Lk_loc4() { fn_00b975e8(k); } };
struct Fc_loc4 { virtual ~Fc_loc4() {} u32 m_r; Fc_loc4(u32 r = 0) : m_r(r) {} void inc() { Lk_loc4 l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc4* dec() { Lk_loc4 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_loc4 : Fc_loc4 { Fc_loc4** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc4(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_loc4(); static Li_loc4* init() __asm__("fn_00bb204c"); Li_loc4(const Li_loc4& r); static void add(Li_loc4* t, Fc_loc4* f, sz id); };
struct Lc_loc4 { Li_loc4* p; Lc_loc4() __asm__("fn_00bb2374"); Lc_loc4(const Lc_loc4& o); Lc_loc4& add(Fc_loc4* f, sz id, sz c); Lc_loc4(const Lc_loc4& a, const Lc_loc4& b, int c); ~Lc_loc4() __asm__("fn_0102b6a4"); static Lc_loc4 global(const Lc_loc4& l); };
extern "C" void fn_00b900b0(void (*)()) throw(); extern "C" void* fn_00ba0ff8(sz) throw();
namespace std { struct bad_alloc : exception { bad_alloc() throw() {} virtual ~bad_alloc() throw(); virtual const char* what() const throw(); }; }
static inline void nm2_loc4() { static const std::bad_alloc nomem; throw nomem; }
static inline void nm_loc4() { static const std::bad_alloc nomem; throw nomem; }
extern Li_loc4* g_01552cc4;
struct Lv_loc4 { u32 z[21]; };
struct Lf_loc4 {
  Lk_loc4 l; Lv_loc4 v; Ss o, n;
  Lf_loc4(const char* q) __asm__("fn_00bb247c");
  Lf_loc4(int c, const char* q);
  ~Lf_loc4() __asm__("fn_00bb0f00");
  
};
extern "C" Lv_loc4* fn_00bbe51c();

static inline void cs_loc4(Ss* t, const Ss& s) { u32 k = s.size(); if (t != &s) { if (t->grow(k)) { memcpy(t->my(), s.my(), k); t->eos(k); } } }
void Li_loc4::add(Li_loc4* t, Fc_loc4* f, sz id) { Lk_loc4 l(0); if (t->m_n <= id) { sz n = id + 1; if (n < 40) n = 40; Fc_loc4** v = (Fc_loc4**)fn_00ba0f5c(t->m_v, n * 4); if (v == 0) nm_loc4(); t->m_v = v; for (; t->m_n < n; ++t->m_n) t->m_v[t->m_n] = 0; } f->inc(); if (t->m_v[id] != 0) delete t->m_v[id]->dec(); t->m_v[id] = f; }
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_loc4(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_loc4(const Ss& s, const char* q) { return cr_loc4(s, 0, s.m_n, q, fn_00b93984(q)); }
extern "C" { void ex_00bb81c0(...); static void __attribute__((noinline)) stub_00bb71ec(Lf_loc4* t, int c, const char* q) { ex_00bb81c0(t, c, q); } }
Lf_loc4::Lf_loc4(int c, const char* q) : l(0), v(*fn_00bbe51c()) { o.asngg(fn_00bbece4(63, 0)); stub_00bb71ec(this, c, q); }
// as ._ZN7Lf_loc4C1EiPKc 00bb81c0
