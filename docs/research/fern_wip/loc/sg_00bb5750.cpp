#define GS_TIDY_DTOR
#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0(); void fn_00bb0bc8(void*); char* fn_00bbece4(int, const char*) throw(); void fn_00ba0fcc(void*) throw(); void* fn_00ba0f5c(void*, sz) throw(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_loc { int k; Lk_loc(int i) : k(i) { fn_00b97664(i); } ~Lk_loc() { fn_00b975e8(k); } };
struct Fc_loc { virtual ~Fc_loc() {} u32 m_r; Fc_loc(u32 r = 0) : m_r(r) {} void inc() { Lk_loc l(0); if (m_r < (u32)-1) ++m_r; } Fc_loc* dec() { Lk_loc l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct F2_loc;
struct Li_loc : Fc_loc { static void add(Li_loc* t, F2_loc* f, sz id) __asm__("fn_00bb6d64"); Fc_loc** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_loc(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_loc(); static Li_loc* init() __asm__("fn_00bb204c"); Li_loc(const Li_loc& r); static void add(Li_loc* t, Fc_loc* f, sz id) __asm__("fn_00bb6d64"); };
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
struct Id_loc { sz i; Id_loc(sz v = 0) : i(v) {} operator sz() __asm__("fn_0102b618"); };
struct bc_loc : std::exception { bc_loc() throw() {} virtual ~bc_loc() throw(); virtual const char* what() const throw(); };
template <class F> static inline const F& uf_loc(const Lc_loc& c, Id_loc& id, const Fc_loc*& sv) {
  Lk_loc l(0); const Fc_loc* ps = sv; sz i = id; const Fc_loc* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_loc(); else { pf = ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }
  return *(const F*)pf;
}


extern Id_loc g_01552ccc;
template <int N> struct Ti_loc { static Id_loc id; }; template <int N> Id_loc Ti_loc<N>::id;
extern const Fc_loc *g_0157f508, *g_0157f50c, *g_0157f514, *g_0157f518, *g_0157f51c, *g_0157f520, *g_0157f52c, *g_0157f530, *g_0157f480;
extern "C" { int fn_00bc0098(); u32 fn_00bc110c(); extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
static Id_loc g_01552f40, g_tpx;  /* defined in this file: both are reached from one address */
#define TPX g_tpx
struct Vc_loc { int a; u32 b; };
static inline Vc_loc gc_loc() { Vc_loc t; t.a = fn_00bc0098(); t.b = fn_00bc110c(); return t; }
struct Tv_loc { void *a, *b, *c; int d; }; static inline Tv_loc gt_loc() { Tv_loc t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }
struct F2_loc { virtual ~F2_loc() __asm__("fn_0102b574"); u32 m_r; F2_loc(u32 r = 0) : m_r(r) {} };
struct Cb_loc : F2_loc { Cb_loc(u32 r = 0) : F2_loc(r) {} virtual ~Cb_loc() __asm__("fn_0102be88"); };
struct Vb_loc : F2_loc { Vb_loc(u32 r = 0) : F2_loc(r) {} virtual ~Vb_loc() __asm__("fn_0102be2c"); };
struct Mb_loc : F2_loc { Mb_loc(u32 r = 0) : F2_loc(r) {} virtual ~Mb_loc() {} };
struct Tb_loc : F2_loc { Tb_loc(u32 r = 0) : F2_loc(r) {} virtual ~Tb_loc() {} };
struct Mm_loc : F2_loc { Mm_loc(u32 r = 0) : F2_loc(r) {} virtual ~Mm_loc() __asm__("fn_0102bc94"); };
struct Ct_loc : Cb_loc { Tv_loc t; Cv_loc v; Ct_loc(const Lf_loc& i, sz r = 0) : Cb_loc(r) { init(i); } virtual ~Ct_loc(); void init(const Lf_loc& i) { t = gt_loc(); v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102b000"); };
struct Ng_loc : F2_loc { Cv_loc v; Ng_loc(const Lf_loc& i, sz r = 0) : F2_loc(r) { init(i); } virtual ~Ng_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102eda0"); };
struct Np_loc : F2_loc { Cv_loc v; Np_loc(const Lf_loc& i, sz r = 0) : F2_loc(r) { init(i); } virtual ~Np_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102ec50"); };
struct Pu_loc : F2_loc { u32 z[4]; Pu_loc(const Lf_loc& i, sz r = 0) : F2_loc(r) { init(i); } virtual ~Pu_loc(); void init(const Lf_loc& i) __asm__("fn_01032698"); static sz cat(const Fc_loc** p = 0) __asm__("fn_01032b44"); };
struct Co_loc : F2_loc { Vc_loc v; Co_loc(const Lf_loc& i, sz r = 0) : F2_loc(r) { init(i); } virtual ~Co_loc(); void init(const Lf_loc&) { v = gc_loc(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102bca0"); };
struct Ms_loc : Mb_loc {  Ms_loc(const Lf_loc& i, sz r = 0) : Mb_loc(r) { init(i); } virtual ~Ms_loc(); void init(const Lf_loc&) {} static sz cat(const Fc_loc** p = 0) __asm__("fn_0102be94"); };
struct Mg_loc : F2_loc { Cv_loc v; Mg_loc(const Lf_loc& i, sz r = 0) : F2_loc(r) { init(i); } virtual ~Mg_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102eb00"); };
struct Mp_loc : Fc_loc { Cv_loc v; Mp_loc(const Lf_loc& i, sz r = 0) : Fc_loc(r) { init(i); } virtual ~Mp_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102e9b0"); };
struct Mu_loc : Mm_loc { u32 z[8]; bool b; u32 w[2]; __attribute__((always_inline)) Mu_loc(const Lf_loc& i, sz r, bool x) : Mm_loc(r), b(x) { init(i); } virtual ~Mu_loc(); void init(const Lf_loc& i) __asm__("fn_01031c64"); };
struct U0_loc : Mu_loc { __attribute__((always_inline)) U0_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, false) {} virtual ~U0_loc(); static sz cat() { return 3; } };
struct U1_loc : Mu_loc { __attribute__((always_inline)) U1_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, true) {} virtual ~U1_loc(); static sz cat() { return 3; } };
struct Tg_loc : Tb_loc { u32 z[5]; Tg_loc(const Lf_loc& i, sz r = 0) : Tb_loc(r) { init(i); } virtual ~Tg_loc(); void init(const Lf_loc& i) __asm__("fn_0103235c"); static sz cat(const Fc_loc** p = 0) __asm__("fn_01033270"); };
struct Tp_loc : F2_loc { Lv_loc t; Cv_loc v; Tp_loc(const Lf_loc& i, sz r = 0) : F2_loc(r), t(*fn_00bbe51c()) { init(i); } virtual ~Tp_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); t = i.tn(); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102eef0"); };
struct Cc_loc : Vb_loc { Cv_loc v; Cc_loc(const Lf_loc& i, sz r = 0) : Vb_loc(r) { init(i); } virtual ~Cc_loc(); void init(const Lf_loc& i) { v = fn_0102b580(&i); } static sz cat(const Fc_loc** p = 0) __asm__("fn_0102e85c"); };
extern "C" { const Ct_loc& fn_0103bdb0(const Lc_loc&); const Pu_loc& fn_01039114(const Lc_loc&); const U0_loc& fn_0103491c(const Lc_loc&); const U1_loc& fn_010346e0(const Lc_loc&); }
#define CAT(F) (((1 << F::cat()) >> 1 & c) != 0)
void w_loc(const Lf_loc& i, int c, Li_loc* p, const Lc_loc* l) { if ((c & 2) != 0) { if (l == 0) Li_loc::add(p, new Ct_loc(i), g_01552f40); else Li_loc::add(p, (Fc_loc*)&fn_0103bdb0(*l), g_01552f40); } if CAT(Ng_loc) { if (l == 0) Li_loc::add(p, new Ng_loc(i), Ti_loc<0>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Ng_loc>(*l, Ti_loc<0>::id, g_0157f508), Ti_loc<0>::id); } if CAT(Np_loc) { if (l == 0) Li_loc::add(p, new Np_loc(i), Ti_loc<1>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Np_loc>(*l, Ti_loc<1>::id, g_0157f50c), Ti_loc<1>::id); } if CAT(Pu_loc) { if (l == 0) Li_loc::add(p, new Pu_loc(i), Ti_loc<2>::id); else Li_loc::add(p, (Fc_loc*)&fn_01039114(*l), Ti_loc<2>::id); } if CAT(Co_loc) { if (l == 0) Li_loc::add(p, new Co_loc(i), Ti_loc<3>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Co_loc>(*l, Ti_loc<3>::id, g_0157f514), Ti_loc<3>::id); } if CAT(Ms_loc) { if (l == 0) Li_loc::add(p, new Ms_loc(i), Ti_loc<4>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Ms_loc>(*l, Ti_loc<4>::id, g_0157f518), Ti_loc<4>::id); } if CAT(Mg_loc) { if (l == 0) Li_loc::add(p, new Mg_loc(i), Ti_loc<5>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Mg_loc>(*l, Ti_loc<5>::id, g_0157f51c), Ti_loc<5>::id); } if CAT(Mp_loc) { if (l == 0) Li_loc::add(p, new Mp_loc(i), Ti_loc<6>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Mp_loc>(*l, Ti_loc<6>::id, g_0157f520), Ti_loc<6>::id); } if CAT(U0_loc) { if (l == 0) Li_loc::add(p, new U0_loc(i), Ti_loc<7>::id); else Li_loc::add(p, (Fc_loc*)&fn_0103491c(*l), Ti_loc<7>::id); } if CAT(U1_loc) { if (l == 0) Li_loc::add(p, new U1_loc(i), Ti_loc<8>::id); else Li_loc::add(p, (Fc_loc*)&fn_010346e0(*l), Ti_loc<8>::id); } if CAT(Tg_loc) { if (l == 0) Li_loc::add(p, new Tg_loc(i), Ti_loc<9>::id); else Li_loc::add(p, (Fc_loc*)&uf_loc<Tg_loc>(*l, Ti_loc<9>::id, g_0157f52c), Ti_loc<9>::id); } if CAT(Tp_loc) { if (l == 0) Li_loc::add(p, new Tp_loc(i), TPX); else Li_loc::add(p, (Fc_loc*)&uf_loc<Tp_loc>(*l, TPX, g_0157f530), TPX); } if CAT(Cc_loc) { if (l == 0) Li_loc::add(p, new Cc_loc(i), g_01552ccc); else Li_loc::add(p, (Fc_loc*)&uf_loc<Cc_loc>(*l, g_01552ccc, g_0157f480), g_01552ccc); } }
// as ._Z5w_locRK6Lf_lociP6Li_locPK6Lc_loc 00bb5750
// as ._Z41__static_initialization_and_destruction_0ii 00bb55b4
// as ._GLOBAL__I__Z5w_locRK6Lf_lociP6Li_locPK6Lc_loc 00bb5740
