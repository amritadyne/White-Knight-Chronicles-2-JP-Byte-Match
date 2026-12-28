#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc { int k; Lk_loc(int i) : k(i) { fn_00b97664(i); } ~Lk_loc() { fn_00b975e8(k); } };
struct Fc_loc { virtual ~Fc_loc() {} u32 m_r; Fc_loc(u32 r = 0) : m_r(r) {} void inc() { Lk_loc l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc* dec() { Lk_loc l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_loc : Fc_loc { Fc_loc** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_loc(); static Li_loc* init() __asm__("fn_00bb204c"); Li_loc(const Li_loc& r); static void add(Li_loc* t, Fc_loc* f, sz id); };
struct Lc_loc { Li_loc* p; Lc_loc() __asm__("fn_00bb2374"); Lc_loc(const Lc_loc& o); Lc_loc& add(Fc_loc* f, sz id, sz c); Lc_loc(const char* q, int c); Lc_loc(const Lc_loc& a, const Lc_loc& b, int c); ~Lc_loc() __asm__("fn_0102b6a4"); static Lc_loc global(const Lc_loc& l); };
extern "C" void fn_00b900b0(void (*)()) throw(); extern "C" void* fn_00ba0ff8(sz) throw();
namespace std { struct bad_alloc : exception { bad_alloc() throw() {} virtual ~bad_alloc() throw(); virtual const char* what() const throw(); }; }
static inline void nm2_loc() { static const std::bad_alloc nomem; throw nomem; }
static inline void nm_loc() { static const std::bad_alloc nomem; throw nomem; }
extern Li_loc* g_01552cc4;
struct Lv_loc { u32 z[21]; };
struct Lf_loc {
  Lk_loc l; Lv_loc v; Ss o, n;
  Lf_loc(const char* q) __asm__("fn_00bb247c");
  Lf_loc(int c, const char* q);
  ~Lf_loc() __asm__("fn_00bb0f00");
  Ss name() const { return n; }
  static Lf_loc* add(Lf_loc* t, int c, const char* q);
};
extern "C" Lv_loc* fn_00bbe51c();

static inline void cs_loc(Ss* t, const Ss& s) { u32 k = s.size(); if (t != &s) { if (t->grow(k)) { memcpy(t->my(), s.my(), k); t->eos(k); } } }
void Li_loc::add(Li_loc* t, Fc_loc* f, sz id) { Lk_loc l(0); if (t->m_n <= id) { sz n = id + 1; if (n < 40) n = 40; Fc_loc** v = (Fc_loc**)fn_00ba0f5c(t->m_v, n * 4); if (v == 0) nm_loc(); t->m_v = v; for (; t->m_n < n; ++t->m_n) t->m_v[t->m_n] = 0; } f->inc(); if (t->m_v[id] != 0) delete t->m_v[id]->dec(); t->m_v[id] = f; }
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
static inline int cr_loc(const Ss& s, u32 o, u32 n0, const char* q, u32 n) { if (s.m_n < o) ((Xb*)&s)->xran(); if (s.m_n - o < n0) n0 = s.m_n - o; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my() + o, q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }
static inline int cq_loc(const Ss& s, const char* q) { return cr_loc(s, 0, s.m_n, q, fn_00b93984(q)); }
Lf_loc* Lf_loc::add(Lf_loc* t, int c, const char* q) { char* r = 0; if (!(q[0] == '*' && q[1] == 0)) { if (c == 0) r = fn_00bbece4(63, 0); else if (c == 63) r = fn_00bbece4(63, q); else { int i = 1; lp: if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q); if (++i <= 6) goto lp; r = fn_00bbece4(63, q); } } if (r == 0) t->n.assign("*"); else if (cq_loc(t->n, "*") != 0) t->n.assign(r); return t; }
struct Cv_loc { u32 a, b; };
struct Sc_loc : Ss { Sc_loc(const Ss& s) __asm__("fn_00bce360"); };
void operator delete(void*) throw() __asm__("fn_00bada68");
extern "C" { Cv_loc fn_0102b580(const Lf_loc*); Fc_loc* fn_00bb0b1c(const Lc_loc*, sz); void fn_0102b5c4(const Fc_loc*); void fn_00bb0aa8(const Fc_loc*); void fn_00bbacec(const Lf_loc&, int, Li_loc*, const Lc_loc*); void fn_00bb5750(const Lf_loc&, int, Li_loc*, const Lc_loc*);
 extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Id_loc { sz i; operator sz() __asm__("fn_0102b618"); };
extern Id_loc g_01552cc8, g_0157f540, g_01557118, g_0155711c, g_0157f46c;
extern const Fc_loc *g_01557128, *g_0157f544, *g_01557120, *g_0157f468;
struct bc_loc : std::exception { bc_loc() throw() {} virtual ~bc_loc() throw(); virtual const char* what() const throw(); };
struct Tv_loc { void *a, *b, *c; int d; }; static inline Tv_loc gt_loc() { Tv_loc t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }
struct Cb_loc : Fc_loc { Cb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Cb_loc() {} };
struct Ct_loc : Cb_loc { Tv_loc v; Ct_loc(const Lf_loc& i, sz r = 0) : Cb_loc(r) { init(i); } virtual ~Ct_loc(); void init(const Lf_loc&) { v = gt_loc(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_01042d88"); };
struct Ng_loc : Fc_loc { Cv_loc v; Ng_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } Ng_loc(sz r = 0) : Fc_loc(r) { init(Lf_loc("C")); } virtual ~Ng_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) { if (p != 0 && *p == 0) *p = new Ng_loc; return 4; } };
struct Np_loc : Fc_loc { Cv_loc v; Np_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } Np_loc(sz r = 0) : Fc_loc(r) { init(Lf_loc("C")); } virtual ~Np_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) { if (p != 0 && *p == 0) *p = new Np_loc; return 4; } };
struct Pu_loc : Fc_loc { u32 z[4]; Pu_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Pu_loc(); void init(const Lf_loc& i) __asm__("fn_01042f04"); };
struct Vb_loc : Fc_loc { Vb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Vb_loc() {} };
struct Cc_loc : Vb_loc { Cc_loc(const Lf_loc& i, sz r = 0) : Vb_loc(r) { init(i); } Cc_loc(sz r = 0) : Vb_loc(r) { init(Lf_loc("C")); } virtual ~Cc_loc(); void init(const Lf_loc&) {} static sz cat(const Fc_loc** p = 0) { if (p != 0 && *p == 0) *p = new Cc_loc; return 2; } };
template <class F> static inline const F& uf_loc(const Lc_loc& c, Id_loc& id, const Fc_loc*& sv) {
  Lk_loc l(0); const Fc_loc* ps = sv; sz i = id; const Fc_loc* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_loc(); else { pf = ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }
  return *(const F*)pf;
}
static inline const Cc_loc& ue_loc(const Lc_loc& c) {
  Lk_loc l(0); const Fc_loc* ps = g_0157f468; sz i = g_0157f46c; const Fc_loc* pf = (const Fc_loc*)fn_00bb0b1c(&c, i);
  if (pf == 0) { if (ps == 0) { if (Cc_loc::cat(&ps) == (sz)-1) throw bc_loc(); g_0157f468 = ps; fn_0102b5c4(ps); fn_00bb0aa8(ps); } pf = (const Fc_loc*)ps; }
  return *(const Cc_loc*)pf;
}
extern "C" const Pu_loc& fn_00bce350(const Lc_loc&);

Li_loc* f_loc(const Lf_loc& i, int c, Li_loc* p, const Lc_loc* l) { if (((1 << Ct_loc::cat()) >> 1 & c) != 0) { if (l == 0) Li_loc::add(p, new Ct_loc(i), g_01552cc8); else Li_loc::add(p, (Fc_loc*)&uf_loc<Ct_loc>(*l, g_01552cc8, g_01557128), g_01552cc8); } if ((c & 8) != 0) { if (l == 0) Li_loc::add(p, new Ng_loc(i), g_0157f540); else Li_loc::add(p, (Fc_loc*)&uf_loc<Ng_loc>(*l, g_0157f540, g_0157f544), g_0157f540); if (l == 0) Li_loc::add(p, new Np_loc(i), g_01557118); else Li_loc::add(p, (Fc_loc*)&uf_loc<Np_loc>(*l, g_01557118, g_01557120), g_01557118); if (l == 0) Li_loc::add(p, new Pu_loc(i), g_0155711c); else Li_loc::add(p, (Fc_loc*)&fn_00bce350(*l), g_0155711c); } if ((c & 2) != 0) { if (l == 0) Li_loc::add(p, new Cc_loc(i), g_0157f46c); else Li_loc::add(p, (Fc_loc*)&ue_loc(*l), g_0157f46c); } fn_00bbacec(i, c, p, l); fn_00bb5750(i, c, p, l); p->m_c = (int)p->m_c | c; p->m_nm.assign(Sc_loc(i.n), 0, (u32)-1); return p; }
Lf_loc::Lf_loc(int c, const char* q) : l(0), v(*fn_00bbe51c()) { o.assign(fn_00bbece4(63, 0)); add(this, c, q); }
Li_loc::Li_loc(const Li_loc& r) : Fc_loc(1), m_v(0), m_n(r.m_n), m_c(r.m_c), m_x(r.m_x), m_nm(r.m_nm, Ss::Cpy()) { if (&r == g_01552cc4) { Lf_loc i("C"); f_loc(i, 63, this, 0); } else { Lk_loc l(0); if (0 < m_n) { m_v = (Fc_loc**)fn_00ba0ff8(m_n * 4); if (m_v == 0) nm2_loc(); for (sz n = m_n; 0 < n; ) { --n; Fc_loc* f = r.m_v[n]; m_v[n] = f; if (f != 0) f->inc(); } } } }
Lc_loc& Lc_loc::add(Fc_loc* f, sz id, sz c) { if (1 < p->m_r) { p->dec(); p = new Li_loc(*p); } Li_loc::add(p, f, id); if (c != 0) p->m_nm.assign("*"); return *this; }
Lc_loc::Lc_loc(const Lc_loc& a, const Lc_loc& b, int c) : p(new Li_loc(*a.p)) { try { Lf_loc i(a.p->m_c, a.p->m_nm.my()); f_loc(*Lf_loc::add(&i, b.p->m_c & c, b.p->m_nm.my()), c, p, &b); } catch (...) { delete p->dec(); throw; } }
struct St_loc : Ss { St_loc(const char* q) : Ss(q) {} ~St_loc() { for (int i = 0; i < 2; ++i) ; } };
Lc_loc::Lc_loc(const char* q, int c) : p(new Li_loc) { try { Li_loc::init(); Lf_loc i(c, q); if (cq_loc(i.name(), "*") == 0) throw std::runtime_error(St_loc("bad locale name")); f_loc(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }
// as ._ZN6Li_loc3addEPS_P6Fc_locj 00bb6d64
// as ._ZN6Li_locC1ERKS_ 00bb8f28
// as ._ZN6Lf_loc3addEPS_iPKc 00bb71ec
// as ._ZN6Lf_locC1EiPKc 00bb7f28
// as ._ZN6Lc_loc3addEP6Fc_locjj 00bb92ec
// as ._Z5f_locRK6Lf_lociP6Li_locPK6Lc_loc 00bb75f4
// as ._ZN6Lc_locC2ERKS_S1_i 00bba330
// as ._ZN6Lc_locC1ERKS_S1_i 00bba540
// as ._ZN6Lc_locC1EPKci 00bb8614
// as ._ZN6Lc_locC2EPKci 00bb8a9c
