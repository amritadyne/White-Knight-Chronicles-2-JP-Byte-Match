// flags: -O2
#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void* fn_00bc00b0() throw(); void fn_00bb0bc8(void*) throw(); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_00bb75f4 { int k; Lk_00bb75f4(int i) : k(i) { fn_00b97664(i); } ~Lk_00bb75f4() { fn_00b975e8(k); } };
struct Fc_00bb75f4 { virtual ~Fc_00bb75f4() {} u32 m_r; Fc_00bb75f4(u32 r = 0) : m_r(r) {} void inc() { Lk_00bb75f4 l(0); if (m_r < (u32)-1) ++m_r; } Fc_00bb75f4* dec() { Lk_00bb75f4 l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_00bb75f4 : Fc_00bb75f4 { Fc_00bb75f4** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_00bb75f4(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_00bb75f4(); static Li_00bb75f4* init() __asm__("fn_00bb204c"); static void add(Li_00bb75f4* t, Fc_00bb75f4* f, sz id) __asm__("fn_00bb6d64"); };
struct Lc_00bb75f4 { Li_00bb75f4* p; Lc_00bb75f4() __asm__("fn_00bb2374"); Lc_00bb75f4(const Lc_00bb75f4& o); ~Lc_00bb75f4() __asm__("fn_0102b6a4"); static Lc_00bb75f4 global(const Lc_00bb75f4& l); };
struct Lv_00bb75f4 { u32 z[21]; }; struct Cv_00bb75f4 { u32 a, b; };
struct Lf_00bb75f4 { Lk_00bb75f4 l; Lv_00bb75f4 v; Ss o, n; Lf_00bb75f4(const char* q) __asm__("fn_00bb247c"); ~Lf_00bb75f4() __asm__("fn_00bb0f00"); };
struct Sc_00bb75f4 : Ss { Sc_00bb75f4(const Ss& s) __asm__("fn_00bce360"); };
void operator delete(void*) throw() __asm__("fn_00bada68");
extern "C" { Cv_00bb75f4 fn_0102b580(const Lf_00bb75f4*); Fc_00bb75f4* fn_00bb0b1c(const Lc_00bb75f4*, sz); void fn_0102b5c4(const Fc_00bb75f4*); void fn_00bb0aa8(const Fc_00bb75f4*); void fn_00bbacec(const Lf_00bb75f4&, int, Li_00bb75f4*, const Lc_00bb75f4*); void fn_00bb5750(const Lf_00bb75f4&, int, Li_00bb75f4*, const Lc_00bb75f4*);
 extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Id_00bb75f4 { sz i; operator sz() __asm__("fn_0102b618"); };
extern Id_00bb75f4 g_01552cc8, g_0157f540, g_01557118, g_0155711c, g_0157f46c;
extern const Fc_00bb75f4 *g_01557128, *g_0157f544, *g_01557120, *g_0157f468;
struct bc_00bb75f4 : std::exception { bc_00bb75f4() throw() {} virtual ~bc_00bb75f4() throw(); virtual const char* what() const throw(); };
struct Tv_00bb75f4 { void *a, *b, *c; int d; }; static inline Tv_00bb75f4 gt_00bb75f4() { Tv_00bb75f4 t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }
struct Cb_00bb75f4 : Fc_00bb75f4 { Cb_00bb75f4(u32 r = 0) : Fc_00bb75f4(r) {} virtual ~Cb_00bb75f4() {} };
struct Ct_00bb75f4 : Cb_00bb75f4 { Tv_00bb75f4 v; Ct_00bb75f4(const Lf_00bb75f4& i, sz r = 0) : Cb_00bb75f4(r) { init(i); } virtual ~Ct_00bb75f4(); void init(const Lf_00bb75f4&) { v = gt_00bb75f4(); } static sz cat(const Fc_00bb75f4** p = 0) __asm__("fn_01042d88"); };
struct Ng_00bb75f4 : Fc_00bb75f4 { Cv_00bb75f4 v; Ng_00bb75f4(const Lf_00bb75f4& i, sz r = 0) : Fc_00bb75f4(r) { init(i); } Ng_00bb75f4(sz r = 0) : Fc_00bb75f4(r) { init(Lf_00bb75f4("C")); } virtual ~Ng_00bb75f4(); void init(const Lf_00bb75f4& i) { v = fn_0102b580(&i); } static sz cat(const Fc_00bb75f4** p = 0) { if (p != 0 && *p == 0) *p = new Ng_00bb75f4; return 4; } };
struct Np_00bb75f4 : Fc_00bb75f4 { Cv_00bb75f4 v; Np_00bb75f4(const Lf_00bb75f4& i, sz r = 0) : Fc_00bb75f4(r) { init(i); } Np_00bb75f4(sz r = 0) : Fc_00bb75f4(r) { init(Lf_00bb75f4("C")); } virtual ~Np_00bb75f4(); void init(const Lf_00bb75f4& i) { v = fn_0102b580(&i); } static sz cat(const Fc_00bb75f4** p = 0) { if (p != 0 && *p == 0) *p = new Np_00bb75f4; return 4; } };
struct Pu_00bb75f4 : Fc_00bb75f4 { u32 z[4]; Pu_00bb75f4(const Lf_00bb75f4& i, sz r = 0) : Fc_00bb75f4(r) { init(i); } virtual ~Pu_00bb75f4(); void init(const Lf_00bb75f4& i) __asm__("fn_01042f04"); };
struct Vb_00bb75f4 : Fc_00bb75f4 { Vb_00bb75f4(u32 r = 0) : Fc_00bb75f4(r) {} virtual ~Vb_00bb75f4() {} };
struct Cc_00bb75f4 : Vb_00bb75f4 { Cc_00bb75f4(const Lf_00bb75f4& i, sz r = 0) : Vb_00bb75f4(r) { init(i); } Cc_00bb75f4(sz r = 0) : Vb_00bb75f4(r) { init(Lf_00bb75f4("C")); } virtual ~Cc_00bb75f4(); void init(const Lf_00bb75f4&) {} static sz cat(const Fc_00bb75f4** p = 0) { if (p != 0 && *p == 0) *p = new Cc_00bb75f4; return 2; } };
template <class F> static inline const F& uf_00bb75f4(const Lc_00bb75f4& c, Id_00bb75f4& id, const Fc_00bb75f4*& sv) {
  Lk_00bb75f4 l(0); const Fc_00bb75f4* ps = sv; sz i = id; const Fc_00bb75f4* pf = (const Fc_00bb75f4*)fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = (const Fc_00bb75f4*)ps; else if (F::cat(&ps) == (sz)-1) throw bc_00bb75f4(); else { pf = (const Fc_00bb75f4*)ps; sv = pf; fn_0102b5c4(pf); fn_00bb0aa8(pf); }
  return *(const F*)pf;
}
static inline const Cc_00bb75f4& ue_00bb75f4(const Lc_00bb75f4& c) {
  Lk_00bb75f4 l(0); const Fc_00bb75f4* ps = g_0157f468; sz i = g_0157f46c; const Fc_00bb75f4* pf = (const Fc_00bb75f4*)fn_00bb0b1c(&c, i);
  if (pf == 0) { if (ps == 0) { if (Cc_00bb75f4::cat(&ps) == (sz)-1) throw bc_00bb75f4(); g_0157f468 = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps); } pf = (const Fc_00bb75f4*)ps; }
  return *(const Cc_00bb75f4*)pf;
}
template <class F> static inline const F& ub_00bb75f4(const Lc_00bb75f4& c, Id_00bb75f4& id, const Fc_00bb75f4*& sv) {
  Lk_00bb75f4 l(0); const Fc_00bb75f4* ps = sv; sz i = id; F* pf = (F*)fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = (F*)ps; else if (F::cat(&ps) == (sz)-1) throw bc_00bb75f4(); else { pf = (F*)ps; sv = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps); }
  return *(F*)pf;
}
extern "C" const Pu_00bb75f4& fn_00bce350(const Lc_00bb75f4&);
Li_00bb75f4* f_00bb75f4(const Lf_00bb75f4& i, int c, Li_00bb75f4* p, const Lc_00bb75f4* l) { if (((1 << Ct_00bb75f4::cat()) >> 1 & c) != 0) { if (l == 0) Li_00bb75f4::add(p, new Ct_00bb75f4(i), g_01552cc8); else Li_00bb75f4::add(p, (Fc_00bb75f4*)&uf_00bb75f4<Ct_00bb75f4>(*l, g_01552cc8, g_01557128), g_01552cc8); } if ((c & 8) != 0) { if (l == 0) Li_00bb75f4::add(p, new Ng_00bb75f4(i), g_0157f540); else Li_00bb75f4::add(p, (Fc_00bb75f4*)&ub_00bb75f4<Ng_00bb75f4>(*l, g_0157f540, g_0157f544), g_0157f540); if (l == 0) Li_00bb75f4::add(p, new Np_00bb75f4(i), g_01557118); else Li_00bb75f4::add(p, (Fc_00bb75f4*)&uf_00bb75f4<Np_00bb75f4>(*l, g_01557118, g_01557120), g_01557118); if (l == 0) Li_00bb75f4::add(p, new Pu_00bb75f4(i), g_0155711c); else Li_00bb75f4::add(p, (Fc_00bb75f4*)&fn_00bce350(*l), g_0155711c); } if ((c & 2) != 0) { if (l == 0) Li_00bb75f4::add(p, new Cc_00bb75f4(i), g_0157f46c); else Li_00bb75f4::add(p, (Fc_00bb75f4*)&ue_00bb75f4(*l), g_0157f46c); } fn_00bbacec(i, c, p, l); fn_00bb5750(i, c, p, l); p->m_c = (int)p->m_c | c; p->m_nm.assign(Sc_00bb75f4(i.n), 0, (u32)-1); return p; }
