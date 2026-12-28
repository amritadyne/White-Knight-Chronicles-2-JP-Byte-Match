#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_01027748 {};
extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); int fn_00b90660(char, void*); int fn_00bbea7c(u16, void*); u32 fn_00b90a28(const void*, u32, u32, void*); }
inline void* operator new(__SIZE_TYPE__ n, const Nt_01027748&) throw() { return fn_00bb3234(n); }

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_01027748 { int k; Lk_01027748(int n) : k(n) { fn_00b97664(k); } ~Lk_01027748() { fn_00b975e8(k); } };
struct Mx_01027748 { void* m; Mx_01027748() __asm__("fn_00bb6b74"); ~Mx_01027748() __asm__("fn_00bb6af4"); };
struct Fc_01027748 { virtual ~Fc_01027748() {} u32 r; Fc_01027748(u32 n = 0) : r(n) {} void inc() { Lk_01027748 k(0); if (r < (u32)-1) ++r; } Fc_01027748* dec() { Lk_01027748 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_01027748 : Fc_01027748 { char m[64]; };
struct Lc_01027748 { Lm_01027748* p; Lc_01027748() __asm__("fn_00bb2374"); ~Lc_01027748() throw() { if (p != 0) delete p->dec(); } };
struct Fi_01027748 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_01027748 g_01435080[3];
struct Mb_01027748 { u32 w; u16 a, b; };
struct Fz_01027748 { u32 a, b; u16 c, d; };
extern "C" { extern Fz_01027748 g_01552a78; extern Mb_01027748 g_0157f470; extern const int g_011bf480; }
struct Ps_01027748 { int off; Fz_01027748 fp; Mb_01027748 st; Ps_01027748(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_01027748(Mb_01027748 s, Fz_01027748 f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_01027748*); int fn_00bbe6f0(void*, Fz_01027748*); int fn_00b90958(void*, long, int); }
extern "C" { struct Cv_01027748 { u32 a, b; }; u32 fn_00b95b68(); u32 fn_00b97b68(); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Li_01027748 { u32 z[36]; Li_01027748(const char* q) __asm__("fn_00bb247c"); ~Li_01027748() __asm__("fn_00bb0f00"); Cv_01027748 gc() const { Cv_01027748 c; c.a = fn_00b95b68(); c.b = fn_00b97b68(); return c; } };
struct Id_01027748 { sz i; operator sz(); };
extern int g_01552cd8; extern Id_01027748 g_01552ccc; extern const Fc_01027748* g_0157f480;
inline Id_01027748::operator sz() { if (i == 0) { Lk_01027748 k(0); if (i == 0) i = ++g_01552cd8; } return i; }
extern "C" { Fc_01027748* fn_00bb0b1c(const Lc_01027748*, sz); void fn_00bb0aa8(Fc_01027748*); extern const char g_0122dda8[]; }
struct Cb_01027748 : Fc_01027748 { Cb_01027748(u32 n = 0) : Fc_01027748(n) {} virtual ~Cb_01027748() {} virtual bool an() const throw(); virtual int maxl() const throw(); bool alw() const throw() { return an(); } };
template <class E> struct Cx_01027748 : Cb_01027748 { Cv_01027748 v; Cx_01027748(sz n = 0) : Cb_01027748(n) { Li_01027748 i(g_0122dda8); init(i); } virtual ~Cx_01027748(); void init(const Li_01027748& i) { v = i.gc(); }
  static sz cat(const Fc_01027748** p = 0) { if (p != 0 && *p == 0) *p = new Cx_01027748<E>; return 2; } int outp(Mb_01027748& s, const E* a, const E* b, const E*& c, char* d, char* e, char*& f) const { return out(s, a, b, c, d, e, f); } virtual ~Cx_01027748(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int c5(); virtual int out(Mb_01027748&, const E*, const E*, const E*&, char*, char*, char*&) const; virtual int unshift(Mb_01027748&, char*, char*, char*&) const; int unsh(Mb_01027748& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };
enum Un_01027748 { noinit_01027748 };
template <class E> struct Sb_01027748 { virtual ~Sb_01027748() { delete loc; } virtual void v2(); virtual void v3(); virtual int v4(int c = -1); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_01027748 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_01027748* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  E* pptr() const { return *ipn; } E* epptr() const { return *ipc; } E* pninc() { return (*ipn)++; } void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_01027748(Un_01027748) {} Sb_01027748() : loc(new (*(Nt_01027748*)0) Lc_01027748) { init(); } };
template <class E> struct Fb_01027748 : Sb_01027748<E> { Cx_01027748<E>* cvt; E mc; bool wr; Mb_01027748 st; bool cl; Fi_01027748* fi;
  Fb_01027748(Un_01027748 u) : Sb_01027748<E>(u) {} explicit Fb_01027748(Fi_01027748* f) : Sb_01027748<E>() { ini(f, 0); } void icv(Cx_01027748<E>* p) { if (p->alw()) cvt = 0; else { cvt = p; Sb_01027748<E>::init(); } } virtual void imbue(const Lc_01027748& l); virtual ~Fb_01027748() { if (cl) close(); }
  E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  static bool putc(E c, Fi_01027748* f) { return fn_00bbea7c(c, f) != -1; } void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_01027748 seekoff(int off, int way, int); Ps_01027748 seekpos(Ps_01027748 p, int);
  bool endw(); static bool eqi(const int& a, const int& b) { return a == b; } virtual int v4(int c);
  Fb_01027748* close() { Fb_01027748* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_01027748* f, int w) { static Mb_01027748 sti; cl = w == 1; wr = false; Sb_01027748<E>::init(); if (f != 0) { Sb_01027748<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_01027748 Fb_01027748<E>::seekoff(int off, int way, int) { Fz_01027748 fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01027748(g_011bf480);
  rback(); return Ps_01027748(st, fp); }
template <class E> Ps_01027748 Fb_01027748<E>::seekpos(Ps_01027748 p, int) { Fz_01027748 fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01027748(g_011bf480);
  st = p.st; rback(); return Ps_01027748(st, fp); }
struct bc_01027748 { bc_01027748() throw(); virtual ~bc_01027748() throw(); };
template <class F> static inline F& uf_01027748(const Lc_01027748& c, Id_01027748& id, const Fc_01027748*& sv) {
  Lk_01027748 l(0); const Fc_01027748* ps = sv; sz i = id; const Fc_01027748* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc_01027748(); else { pf = ps; sv = ps; ((Fc_01027748*)pf)->inc(); fn_00bb0aa8((Fc_01027748*)pf); }
  return *(F*)pf;
}
template <class E> void Fb_01027748<E>::imbue(const Lc_01027748& l) { icv(&uf_01027748<Cx_01027748<E> >(l, g_01552ccc, g_0157f480)); }
template void Fb_01027748<wchar_t>::imbue(const Lc_01027748&);
// as ._ZN11Fb_01027748IwE5imbueERK11Lc_01027748 01027748
