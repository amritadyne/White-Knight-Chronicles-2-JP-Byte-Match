#define XS_FILL
#include "wkc2_xstring.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_010264c0 {};
extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); u32 fn_00b90a28(const void*, u32, u32, void*); }
inline void* operator new(__SIZE_TYPE__ n, const Nt_010264c0&) throw() { return fn_00bb3234(n); }

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_010264c0 { int k; Lk_010264c0(int n) : k(n) { fn_00b97664(k); } ~Lk_010264c0() { fn_00b975e8(k); } };
struct Mx_010264c0 { void* m; Mx_010264c0() __asm__("fn_00bb6b74"); ~Mx_010264c0() __asm__("fn_00bb6af4"); };
struct Fc_010264c0 { virtual ~Fc_010264c0(); u32 r; Fc_010264c0* dec() { Lk_010264c0 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_010264c0 : Fc_010264c0 { char m[64]; };
struct Lc_010264c0 { Lm_010264c0* p; Lc_010264c0() __asm__("fn_00bb2374"); ~Lc_010264c0() throw() { if (p != 0) delete p->dec(); } };
struct Fi_010264c0 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_010264c0 g_01435080[3];
struct Mb_010264c0 { u32 w; u16 a, b; };
struct Fz_010264c0 { u32 a, b; u16 c, d; };
extern "C" { extern Fz_010264c0 g_01552a78; extern Mb_010264c0 g_0157f470; extern const int g_011bf480; }
struct Ps_010264c0 { int off; Fz_010264c0 fp; Mb_010264c0 st; Ps_010264c0(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_010264c0(Mb_010264c0 s, Fz_010264c0 f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_010264c0*); int fn_00bbe6f0(void*, Fz_010264c0*); int fn_00b90958(void*, long, int); }
struct Cx_010264c0 { virtual ~Cx_010264c0(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int c5(); virtual int c6(); virtual int unshift(Mb_010264c0&, char*, char*, char*&) const; int unsh(Mb_010264c0& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };
enum Un_010264c0 { noinit_010264c0 };
template <class E> struct Sb_010264c0 { virtual ~Sb_010264c0() { delete loc; } virtual void v2(); virtual void v3(); virtual int v4(int c = -1); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_010264c0 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_010264c0* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_010264c0(Un_010264c0) {} Sb_010264c0() : loc(new (*(Nt_010264c0*)0) Lc_010264c0) { init(); } };
template <class E> struct Fb_010264c0 : Sb_010264c0<E> { Cx_010264c0* cvt; E mc; bool wr; Mb_010264c0 st; bool cl; Fi_010264c0* fi;
  Fb_010264c0(Un_010264c0 u) : Sb_010264c0<E>(u) {} explicit Fb_010264c0(Fi_010264c0* f) : Sb_010264c0<E>() { ini(f, 0); } virtual ~Fb_010264c0() { if (cl) close(); }
  E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_010264c0 seekoff(int off, int way, int); Ps_010264c0 seekpos(Ps_010264c0 p, int);
  static bool eqi(const int& a, const int& b) { return a == b; } bool endw();
  Fb_010264c0* close() { Fb_010264c0* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_010264c0* f, int w) { static Mb_010264c0 sti; cl = w == 1; wr = false; Sb_010264c0<E>::init(); if (f != 0) { Sb_010264c0<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_010264c0 Fb_010264c0<E>::seekoff(int off, int way, int) { Fz_010264c0 fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_010264c0(g_011bf480);
  rback(); return Ps_010264c0(st, fp); }
template <class E> Ps_010264c0 Fb_010264c0<E>::seekpos(Ps_010264c0 p, int) { Fz_010264c0 fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_010264c0(g_011bf480);
  st = p.st; rback(); return Ps_010264c0(st, fp); }
template <class E> bool Fb_010264c0<E>::endw() { if (cvt == 0 || !wr) return true;
  if (eqi(-1, this->v4())) return false;
  Bs<char> s(8, 0);
  for (;;) { char* d; switch (cvt->unsh(st, &*s.my(), &*s.my() + s.size(), d)) {
    case 0: wr = false;
    case 1: { u32 n = d - &*s.my(); if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return false; if (!wr) return true; if (n == 0) s.appendx(8, 0); break; }
    case 3: return true;
    default: return false; } } }
template bool Fb_010264c0<char>::endw();
// as ._ZN11Fb_010264c0IcE4endwEv 010264c0
