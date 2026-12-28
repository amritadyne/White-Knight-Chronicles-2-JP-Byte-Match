#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_01026c7c {};
extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();
inline void* operator new(__SIZE_TYPE__ n, const Nt_01026c7c&) throw() { return fn_00bb3234(n); }
void operator delete(void*) throw() __asm__("fn_00bada68");
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_01026c7c { int k; Lk_01026c7c(int n) : k(n) { fn_00b97664(k); } ~Lk_01026c7c() { fn_00b975e8(k); } };
struct Mx_01026c7c { void* m; Mx_01026c7c() __asm__("fn_00bb6b74"); ~Mx_01026c7c() __asm__("fn_00bb6af4"); };
struct Fc_01026c7c { virtual ~Fc_01026c7c(); u32 r; Fc_01026c7c* dec() { Lk_01026c7c k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_01026c7c : Fc_01026c7c { char m[64]; };
struct Lc_01026c7c { Lm_01026c7c* p; Lc_01026c7c() __asm__("fn_00bb2374"); ~Lc_01026c7c() throw() { if (p != 0) delete p->dec(); } };
struct Fi_01026c7c { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_01026c7c g_01435080[3];
struct Mb_01026c7c { u32 w; u16 a, b; };
struct Fz_01026c7c { int a; Mb_01026c7c s; };
extern "C" { extern Fz_01026c7c g_01552a78; extern Mb_01026c7c g_0157f470; extern const int g_011bf480; }
struct Ps_01026c7c { Fz_01026c7c sp() const { return fp; } operator int() const { return off + fp.a; } int off; Fz_01026c7c fp; Mb_01026c7c st; Ps_01026c7c(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_01026c7c(Mb_01026c7c s, Fz_01026c7c f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_01026c7c*); int fn_00bbe6f0(void*, Fz_01026c7c*); int fn_00b90958(void*, long, int); }
enum Un_01026c7c { noinit_01026c7c };
template <class E> struct Sb_01026c7c { virtual ~Sb_01026c7c() { delete loc; } virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_01026c7c mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_01026c7c* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  E* gptr() const { return *ign; } E* egptr() const { return *igc; } void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_01026c7c(Un_01026c7c) {} Sb_01026c7c() : loc(new (*(Nt_01026c7c*)0) Lc_01026c7c) { init(); } };
template <class E> struct Fb_01026c7c : Sb_01026c7c<E> { void* cvt; E mc; bool wr; Mb_01026c7c st; bool cl; Fi_01026c7c* fi;
  Fb_01026c7c(Un_01026c7c u) : Sb_01026c7c<E>(u) {} explicit Fb_01026c7c(Fi_01026c7c* f) : Sb_01026c7c<E>() { ini(f, 0); } virtual ~Fb_01026c7c() { if (cl) close(); }
  
  void rback() { if (this->gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_01026c7c seekoff(int off, int way, int); Ps_01026c7c seekpos(Ps_01026c7c p, int);
  bool endw() __asm__("fn_010264c0");
  Fb_01026c7c* close() { Fb_01026c7c* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_01026c7c* f, int w) { static Mb_01026c7c sti; cl = w == 1; wr = false; Sb_01026c7c<E>::init(); if (f != 0) { Sb_01026c7c<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_01026c7c Fb_01026c7c<E>::seekoff(int off, int way, int) { Fz_01026c7c fp;
  if (0) { d: off -= (int)sizeof(E); } else if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) goto d;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01026c7c(g_011bf480);
  rback(); return Ps_01026c7c(st, fp); }
template <class E> Ps_01026c7c Fb_01026c7c<E>::seekpos(Ps_01026c7c p, int) { Fz_01026c7c fp = p.sp(); int off = (int)p - fp.a;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01026c7c(g_011bf480);
  st = p.st; rback(); return Ps_01026c7c(st, fp); }
template Fb_01026c7c<char>::~Fb_01026c7c(); template Ps_01026c7c Fb_01026c7c<char>::seekoff(int, int, int); template Ps_01026c7c Fb_01026c7c<char>::seekpos(Ps_01026c7c, int);
// as ._ZN11Fb_01026c7cIcED1Ev 01027044
// as ._ZN11Fb_01026c7cIcED0Ev 010269b4
// as ._ZN11Fb_01026c7cIcE7seekoffEiii 01026e74
// as ._ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci 01026c7c
