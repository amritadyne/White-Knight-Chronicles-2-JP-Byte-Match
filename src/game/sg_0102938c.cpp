#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); }
void operator delete(void*) throw() __asm__("fn_00bada68");
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_0102938c { int k; Lk_0102938c(int i) : k(i) { fn_00b97664(i); } ~Lk_0102938c() { fn_00b975e8(k); } };
struct Fc_0102938c { virtual ~Fc_0102938c() {} u32 r; Fc_0102938c(u32 n = 0) : r(n) {} void inc() { Lk_0102938c k(0); if (r < (u32)-1) ++r; }
  Fc_0102938c* dec() { Lk_0102938c k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_0102938c : Fc_0102938c { char m[64]; };
struct Lc_0102938c { Lm_0102938c* p; Lc_0102938c(const Lc_0102938c& o) throw() : p(o.p) { p->inc(); } ~Lc_0102938c() throw() { if (p != 0) delete p->dec(); } };
struct Cv_0102938c { u32 a, b; }; extern "C" { u32 fn_00b95b68(); u32 fn_00b97b68(); }
struct Li_0102938c { u32 z[36]; Cv_0102938c gc() const { Cv_0102938c c; c.a = fn_00b95b68(); c.b = fn_00b97b68(); return c; } Li_0102938c(const char* q) __asm__("fn_00bb247c"); ~Li_0102938c() __asm__("fn_00bb0f00"); };
struct Id_0102938c { sz i; operator sz(); };
extern int g_01552cd8; extern Id_0102938c g_01552f40; extern const Fc_0102938c* g_0157f48c;
inline Id_0102938c::operator sz() { if (i == 0) { Lk_0102938c k(0); if (i == 0) i = ++g_01552cd8; } return i; }
extern "C" { Fc_0102938c* fn_00bb0b1c(const Lc_0102938c*, sz); void fn_00bb0aa8(Fc_0102938c*); extern const char g_0122dda8[]; extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Tv_0102938c { void *a, *b, *c; int d; }; static inline Tv_0102938c gt_0102938c() { Tv_0102938c t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }
struct Cb_0102938c : Fc_0102938c { Cb_0102938c(u32 n = 0) : Fc_0102938c(n) {} virtual ~Cb_0102938c() {} };
template <class E> struct Ct_0102938c : Cb_0102938c { Tv_0102938c t; Cv_0102938c v; virtual void i1(); virtual void i2(); virtual void i3(); virtual void i4(); virtual int lo2(E*, const E*) const; virtual int lo(E) const; virtual int up2(E*, const E*) const; virtual int up(E) const; virtual E dw(char) const; 
  E widen(char ch) const { return dw(ch); }
  Ct_0102938c(sz n = 0) : Cb_0102938c(n) { Li_0102938c i(g_0122dda8); init(i); } virtual ~Ct_0102938c(); void init(const Li_0102938c& i) { t = gt_0102938c(); v = i.gc(); }
  static sz cat(const Fc_0102938c** p = 0) { if (p != 0 && *p == 0) *p = new Ct_0102938c<E>; return 2; } };
struct bc_0102938c { bc_0102938c() throw(); virtual ~bc_0102938c() throw(); };
template <class F> static inline const F& uf_0102938c(const Lc_0102938c& c, Id_0102938c& id, const Fc_0102938c*& sv) {
  Lk_0102938c l(0); const Fc_0102938c* ps = sv; sz i = id; const Fc_0102938c* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_0102938c(); else { pf = ps; sv = ps; ((Fc_0102938c*)pf)->inc(); fn_00bb0aa8((Fc_0102938c*)pf); }
  return *(const F*)pf;
}
struct Ib_0102938c { virtual ~Ib_0102938c(); u32 sr; u32 st; u32 z[6]; Lc_0102938c* loc; void init() __asm__("fn_00baed40"); static void addstd(Ib_0102938c* t) __asm__("fn_00badcb0"); void clr(u32 s, bool r) __asm__("fn_00bae3b8"); Lc_0102938c getl() const { return *loc; } int rdst() const { return st; } };
template <class E> struct Io_0102938c : Ib_0102938c { void* sb; void* tie; E fill; 
  void clear(int s, bool r = false) { Ib_0102938c::clr(sb == 0 ? s | 4 : s, r); }
  E widen(char c) const { const Ct_0102938c<E>& f = uf_0102938c<Ct_0102938c<E> >(getl(), g_01552f40, g_0157f48c); return f.widen(c); }
  void init(void* b, bool std); };
template <class E> void Io_0102938c<E>::init(void* b, bool std) { Ib_0102938c::init(); sb = b; tie = 0; fill = widen(' '); if (sb == 0) Ib_0102938c::clr(st | 4, false); if (std) Ib_0102938c::addstd(this); else sr = 0; }
template void Io_0102938c<wchar_t>::init(void*, bool);
// as ._ZN11Io_0102938cIwE4initEPvb 0102938c
