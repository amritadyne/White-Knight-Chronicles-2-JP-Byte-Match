#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_0102a5f8 {};
extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();
inline void* operator new(__SIZE_TYPE__ n, const Nt_0102a5f8&) throw() { return fn_00bb3234(n); }
void operator delete(void*) throw() __asm__("fn_00bada68");
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_0102a5f8 { int k; Lk_0102a5f8(int n) : k(n) { fn_00b97664(k); } ~Lk_0102a5f8() { fn_00b975e8(k); } };
struct Mx_0102a5f8 { void* m; Mx_0102a5f8() __asm__("fn_00bb6b74"); ~Mx_0102a5f8() __asm__("fn_00bb6af4"); };
struct Fc_0102a5f8 { virtual ~Fc_0102a5f8(); u32 r; Fc_0102a5f8* dec() { Lk_0102a5f8 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_0102a5f8 : Fc_0102a5f8 { char m[64]; };
struct Lc_0102a5f8 { Lm_0102a5f8* p; Lc_0102a5f8() __asm__("fn_00bb2374"); ~Lc_0102a5f8() throw() { if (p != 0) delete p->dec(); } };
struct Fi_0102a5f8 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_0102a5f8 g_01435080[3];
struct Mb_0102a5f8 { u32 w; u16 a, b; };
struct Fz_0102a5f8 { int a; Mb_0102a5f8 s; };
extern "C" { extern Fz_0102a5f8 g_01552a78; extern Mb_0102a5f8 g_0157f478; extern const int g_011bf480; }
struct Ps_0102a5f8 { Fz_0102a5f8 sp() const { return fp; } operator int() const { return off + fp.a; } int off; Fz_0102a5f8 fp; Mb_0102a5f8 st; Ps_0102a5f8(int o) : off(o), fp(g_01552a78), st(g_0157f478) {} Ps_0102a5f8(Mb_0102a5f8 s, Fz_0102a5f8 f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_0102a5f8*); int fn_00bbe6f0(void*, Fz_0102a5f8*); int fn_00b90958(void*, long, int); }
enum Un_0102a5f8 { noinit_0102a5f8 };
template <class E> struct Sb_0102a5f8 { virtual ~Sb_0102a5f8() { delete loc; } virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_0102a5f8 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_0102a5f8* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  E* gptr() const { return *ign; } E* egptr() const { return *igc; } void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_0102a5f8(Un_0102a5f8) {} Sb_0102a5f8() : loc(new (*(Nt_0102a5f8*)0) Lc_0102a5f8) { init(); } };
template <class E> struct Fb_0102a5f8 : Sb_0102a5f8<E> { void* cvt; E mc; bool wr; Mb_0102a5f8 st; bool cl; Fi_0102a5f8* fi;
  Fb_0102a5f8(Un_0102a5f8 u) : Sb_0102a5f8<E>(u) {} explicit Fb_0102a5f8(Fi_0102a5f8* f) : Sb_0102a5f8<E>() { ini(f, 0); } virtual ~Fb_0102a5f8() { if (cl) close(); }
  
  void rback() { if (this->gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_0102a5f8 seekoff(int off, int way, int); Ps_0102a5f8 seekpos(Ps_0102a5f8 p, int);
  bool endw() __asm__("fn_01029e3c");
  Fb_0102a5f8* close() { Fb_0102a5f8* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_0102a5f8* f, int w) { static Mb_0102a5f8 sti; cl = w == 1; wr = false; Sb_0102a5f8<E>::init(); fi = f; st = sti; cvt = 0; } };
template <class E> Ps_0102a5f8 Fb_0102a5f8<E>::seekoff(int off, int way, int) { Fz_0102a5f8 fp;
  if (0) { d: off -= (int)sizeof(E); } else if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) goto d;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_0102a5f8(g_011bf480);
  rback(); return Ps_0102a5f8(st, fp); }
template <class E> Ps_0102a5f8 Fb_0102a5f8<E>::seekpos(Ps_0102a5f8 p, int) { Fz_0102a5f8 fp = p.sp(); int off = (int)p - fp.a;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_0102a5f8(g_011bf480);
  st = p.st; rback(); return Ps_0102a5f8(st, fp); }
template Fb_0102a5f8<wchar_t>::~Fb_0102a5f8(); template Ps_0102a5f8 Fb_0102a5f8<wchar_t>::seekoff(int, int, int); template Ps_0102a5f8 Fb_0102a5f8<wchar_t>::seekpos(Ps_0102a5f8, int);
// as ._ZN11Fb_0102a5f8IwED1Ev 0102a9c0
// as ._ZN11Fb_0102a5f8IwED0Ev 0102a330
// as ._ZN11Fb_0102a5f8IwE7seekoffEiii 0102a7f0
// as ._ZN11Fb_0102a5f8IwE7seekposE11Ps_0102a5f8i 0102a5f8
