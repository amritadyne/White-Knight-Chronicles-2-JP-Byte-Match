#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); }
void operator delete(void*) throw() __asm__("fn_00bada68");
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_01025564 { int k; Lk_01025564(int i) : k(i) { fn_00b97664(i); } ~Lk_01025564() { fn_00b975e8(k); } };
struct Fc_01025564 { virtual ~Fc_01025564() {} u32 r; Fc_01025564(u32 n = 0) : r(n) {} void inc() { Lk_01025564 k(0); if (r < (u32)-1) ++r; }
  Fc_01025564* dec() { Lk_01025564 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_01025564 : Fc_01025564 { char m[64]; };
struct Lc_01025564 { Lm_01025564* p; Lc_01025564(const Lc_01025564& o) throw() : p(o.p) { p->inc(); } ~Lc_01025564() throw() { if (p != 0) delete p->dec(); } };
struct Li_01025564 { u32 z[36]; Li_01025564(const char* q) __asm__("fn_00bb247c"); ~Li_01025564() __asm__("fn_00bb0f00"); };
struct Id_01025564 { sz i; operator sz(); };
extern int g_01552cd8; extern Id_01025564 g_01552cc8; extern const Fc_01025564* g_01557128;
inline Id_01025564::operator sz() { if (i == 0) { Lk_01025564 k(0); if (i == 0) i = ++g_01552cd8; } return i; }
extern "C" { Fc_01025564* fn_00bb0b1c(const Lc_01025564*, sz); void fn_00bb0aa8(Fc_01025564*); extern const char g_0122dc10[]; extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Tv_01025564 { void *a, *b, *c; int d; }; static inline Tv_01025564 gt_01025564() { Tv_01025564 t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }
struct Cb_01025564 : Fc_01025564 { Cb_01025564(u32 n = 0) : Fc_01025564(n) {} virtual ~Cb_01025564() {} };
template <class E> struct Ct_01025564 : Cb_01025564 { Tv_01025564 t; virtual int lo2(E*, const E*) const; virtual int lo(E) const; virtual int up2(E*, const E*) const; virtual int up(E) const; virtual E dw(char) const; 
  E widen(char ch) const { return dw(ch); }
  Ct_01025564(sz n = 0) : Cb_01025564(n) { Li_01025564 i(g_0122dc10); init(i); } virtual ~Ct_01025564(); void init(const Li_01025564&) { t = gt_01025564(); }
  static sz cat(const Fc_01025564** p = 0) { if (p != 0 && *p == 0) *p = new Ct_01025564<E>; return 2; } };
struct bc_01025564 { bc_01025564() throw(); virtual ~bc_01025564() throw(); };
template <class F> static inline const F& uf_01025564(const Lc_01025564& c, Id_01025564& id, const Fc_01025564*& sv) {
  Lk_01025564 l(0); const Fc_01025564* ps = sv; sz i = id; const Fc_01025564* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_01025564(); else { pf = ps; sv = ps; ((Fc_01025564*)pf)->inc(); fn_00bb0aa8((Fc_01025564*)pf); }
  return *(const F*)pf;
}
struct Ib_01025564 { virtual ~Ib_01025564(); u32 sr; u32 st; u32 z[6]; Lc_01025564* loc; void init() __asm__("fn_00baed40"); static void addstd(Ib_01025564* t) __asm__("fn_00badcb0"); void clr(u32 s, bool r) __asm__("fn_00bae3b8"); Lc_01025564 getl() const { return *loc; } int rdst() const { return st; } };
template <class E> struct Io_01025564 : Ib_01025564 { void* sb; void* tie; E fill; 
  void clear(int s, bool r = false) { Ib_01025564::clr(sb == 0 ? s | 4 : s, r); }
  E widen(char c) const { const Ct_01025564<E>& f = uf_01025564<Ct_01025564<E> >(getl(), g_01552cc8, g_01557128); return f.widen(c); }
  void init(void* b, bool std); };
template <class E> void Io_01025564<E>::init(void* b, bool std) { Ib_01025564::init(); sb = b; tie = 0; fill = widen(' '); if (sb == 0) Ib_01025564::clr(st | 4, false); if (std) Ib_01025564::addstd(this); else sr = 0; }
template void Io_01025564<char>::init(void*, bool);
// as ._ZN11Io_01025564IcE4initEPvb 01025564
