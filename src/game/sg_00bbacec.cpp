// The C++ library's _Locimp::_Makexloc: installs collate, messages, the money and the time facets for wchar_t.
#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc { int k; Lk_loc(int i) : k(i) { fn_00b97664(i); } ~Lk_loc() { fn_00b975e8(k); } };
struct Fc_loc { virtual ~Fc_loc() {} u32 m_r; Fc_loc(u32 r = 0) : m_r(r) {} void inc() { Lk_loc l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc* dec() { Lk_loc l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_loc : Fc_loc { Fc_loc** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_loc(); static Li_loc* init() __asm__("fn_00bb204c"); Li_loc(const Li_loc& r); static void add(Li_loc* t, Fc_loc* f, sz id) __asm__("fn_00bb6d64"); };
struct Lc_loc { Li_loc* p; Lc_loc() __asm__("fn_00bb2374"); Lc_loc(const Lc_loc& o); Lc_loc& add(Fc_loc* f, sz id, sz c); Lc_loc(const Lc_loc& a, const Lc_loc& b, int c); ~Lc_loc() __asm__("fn_0102b6a4"); static Lc_loc global(const Lc_loc& l); };
extern "C" void fn_00b900b0(void (*)()) throw(); extern "C" void* fn_00ba0ff8(sz) throw();
extern Li_loc* g_01552cc4;
struct Lv_loc { u32 z[21]; };
struct Lf_loc {
  Lk_loc l; Lv_loc v; Ss o, n;
  Lf_loc(const char* q) __asm__("fn_00bb247c");
  Lf_loc(int c, const char* q);
  Lv_loc tn() const { return v; }
  ~Lf_loc() __asm__("fn_00bb0f00");
  static Lf_loc* add(Lf_loc* t, int c, const char* q);
};
extern "C" Lv_loc* fn_00bbe51c();
extern "C" int fn_00b9c258(const void*, const void*, sz) throw();
struct Cv_loc { u32 a, b; };
void operator delete(void*) throw() __asm__("fn_00bada68");
extern "C" { Cv_loc fn_0102b580(const Lf_loc*); Fc_loc* fn_00bb0b1c(const Lc_loc*, sz); void fn_0102b5c4(const Fc_loc*); void fn_00bb0aa8(const Fc_loc*); void fn_00bbacec(const Lf_loc&, int, Li_loc*, const Lc_loc*); void fn_00bb5750(const Lf_loc&, int, Li_loc*, const Lc_loc*);
 extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Id_loc { sz i; operator sz() __asm__("fn_0102b618"); };
struct bc_loc : std::exception { bc_loc() throw() {} virtual ~bc_loc() throw(); virtual const char* what() const throw(); };
struct Cb_loc : Fc_loc { Cb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Cb_loc() {} };
struct Vb_loc : Fc_loc { Vb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Vb_loc() {} };
template <class F> static inline const F& uf_loc(const Lc_loc& c, Id_loc& id, const Fc_loc*& sv) {
  Lk_loc l(0); const Fc_loc* ps = sv; sz i = id; const Fc_loc* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_loc(); else { pf = ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }
  return *(const F*)pf;
}
extern Id_loc g_0157f588, g_0157f58c, g_0157f590, g_0157f594, g_0157f598, g_0157f59c, g_0157f5a0, g_0157f5a4;
extern const Fc_loc *g_0157f5a8, *g_0157f5ac, *g_0157f5b0, *g_0157f5b4, *g_0157f5c0, *g_0157f5c4;
extern "C" { int fn_00bc0098(); u32 fn_00bc110c(); }
struct Vc_loc { int a; u32 b; };
static inline Vc_loc gc_loc() { Vc_loc t; t.a = fn_00bc0098(); t.b = fn_00bc110c(); return t; }
struct Co_loc : Fc_loc { Vc_loc v; Co_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Co_loc(); void init(const Lf_loc&) { v = gc_loc(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0104991c"); };
struct Mb_loc : Fc_loc { Mb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Mb_loc() {} };
struct Ms_loc : Mb_loc { Ms_loc(const Lf_loc& i, sz r = 0) : Mb_loc(r) { init(i); } virtual ~Ms_loc(); void init(const Lf_loc&) {} static sz cat(const Fc_loc** p = 0) __asm__("fn_01049b80"); };
struct Mg_loc : Fc_loc { Cv_loc v; Mg_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Mg_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_01049ea0"); };
struct Mp_loc : Fc_loc { Cv_loc v; Mp_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Mp_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_01049d50"); };
struct Mm_loc : Fc_loc { Mm_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Mm_loc() __asm__("fn_0102bc94"); };
struct Mu_loc : Mm_loc { u32 z[8]; bool b; u32 w[2]; __attribute__((always_inline)) Mu_loc(const Lf_loc& i, sz r, bool x) : Mm_loc(r), b(x) { init(i); } virtual ~Mu_loc(); void init(const Lf_loc& i) __asm__("fn_0104a720"); };
struct U0_loc : Mu_loc { __attribute__((always_inline)) U0_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, false) {} virtual ~U0_loc(); static sz cat(const Fc_loc** p = 0) __asm__("fn_0104abf4"); };
struct U1_loc : Mu_loc { __attribute__((always_inline)) U1_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, true) {} virtual ~U1_loc(); static sz cat(const Fc_loc** p = 0) { return 3; } };
struct Tb_loc : Fc_loc { Tb_loc(u32 r = 0) : Fc_loc(r) {} virtual ~Tb_loc() {} };
struct Tg_loc : Tb_loc { u32 z[5]; Tg_loc(const Lf_loc& i, sz r = 0) : Tb_loc(r) { init(i); } virtual ~Tg_loc(); void init(const Lf_loc& i) __asm__("fn_01049ff0"); static sz cat(const Fc_loc** p = 0) __asm__("fn_0104a334"); };
struct Tp_loc : Fc_loc { Lv_loc t; Cv_loc v; Tp_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r), t(*fn_00bbe51c()) { init(i); } virtual ~Tp_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); t = i.tn(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0104a184"); };
extern "C" { const U0_loc& fn_01051114(const Lc_loc&); const U1_loc& fn_0104f618(const Lc_loc&); }
#define CAT(F) (((1 << F::cat()) >> 1 & c) != 0)
void x_loc(const Lf_loc& i, int c, Li_loc* p, const Lc_loc* l) { if CAT(Co_loc) { if (l == 0) Li_loc::add(p, new Co_loc(i), g_0157f588); else Li_loc::add(p, (Fc_loc*)&uf_loc<Co_loc>(*l, g_0157f588, g_0157f5a8), g_0157f588); } if CAT(Ms_loc) { if (l == 0) Li_loc::add(p, new Ms_loc(i), g_0157f58c); else Li_loc::add(p, (Fc_loc*)&uf_loc<Ms_loc>(*l, g_0157f58c, g_0157f5ac), g_0157f58c); } if CAT(Mg_loc) { if (l == 0) Li_loc::add(p, new Mg_loc(i), g_0157f590); else Li_loc::add(p, (Fc_loc*)&uf_loc<Mg_loc>(*l, g_0157f590, g_0157f5b0), g_0157f590); } if CAT(Mp_loc) { if (l == 0) Li_loc::add(p, new Mp_loc(i), g_0157f594); else Li_loc::add(p, (Fc_loc*)&uf_loc<Mp_loc>(*l, g_0157f594, g_0157f5b4), g_0157f594); } if CAT(U0_loc) { if (l == 0) Li_loc::add(p, new U0_loc(i), g_0157f598); else Li_loc::add(p, (Fc_loc*)&fn_01051114(*l), g_0157f598); } if CAT(U1_loc) { if (l == 0) Li_loc::add(p, new U1_loc(i), g_0157f59c); else Li_loc::add(p, (Fc_loc*)&fn_0104f618(*l), g_0157f59c); } if CAT(Tg_loc) { if (l == 0) Li_loc::add(p, new Tg_loc(i), g_0157f5a0); else Li_loc::add(p, (Fc_loc*)&uf_loc<Tg_loc>(*l, g_0157f5a0, g_0157f5c0), g_0157f5a0); } if CAT(Tp_loc) { if (l == 0) Li_loc::add(p, new Tp_loc(i), g_0157f5a4); else Li_loc::add(p, (Fc_loc*)&uf_loc<Tp_loc>(*l, g_0157f5a4, g_0157f5c4), g_0157f5a4); } }
