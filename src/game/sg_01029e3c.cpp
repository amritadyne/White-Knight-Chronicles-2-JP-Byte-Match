#define XS_FILL
#include "wkc2_xstring.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_01029e3c {};
extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); u32 fn_00b90a28(const void*, u32, u32, void*); }
inline void* operator new(__SIZE_TYPE__ n, const Nt_01029e3c&) throw() { return fn_00bb3234(n); }

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_01029e3c { int k; Lk_01029e3c(int n) : k(n) { fn_00b97664(k); } ~Lk_01029e3c() { fn_00b975e8(k); } };
struct Mx_01029e3c { void* m; Mx_01029e3c() __asm__("fn_00bb6b74"); ~Mx_01029e3c() __asm__("fn_00bb6af4"); };
struct Fc_01029e3c { virtual ~Fc_01029e3c(); u32 r; Fc_01029e3c* dec() { Lk_01029e3c k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_01029e3c : Fc_01029e3c { char m[64]; };
struct Lc_01029e3c { Lm_01029e3c* p; Lc_01029e3c() __asm__("fn_00bb2374"); ~Lc_01029e3c() throw() { if (p != 0) delete p->dec(); } };
struct Fi_01029e3c { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_01029e3c g_01435080[3];
struct Mb_01029e3c { u32 w; u16 a, b; };
struct Fz_01029e3c { u32 a, b; u16 c, d; };
extern "C" { extern Fz_01029e3c g_01552a78; extern Mb_01029e3c g_0157f470; extern const int g_011bf480; }
struct Ps_01029e3c { int off; Fz_01029e3c fp; Mb_01029e3c st; Ps_01029e3c(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_01029e3c(Mb_01029e3c s, Fz_01029e3c f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_01029e3c*); int fn_00bbe6f0(void*, Fz_01029e3c*); int fn_00b90958(void*, long, int); }
struct Cx_01029e3c { virtual ~Cx_01029e3c(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int c5(); virtual int c6(); virtual int unshift(Mb_01029e3c&, char*, char*, char*&) const; int unsh(Mb_01029e3c& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };
enum Un_01029e3c { noinit_01029e3c };
template <class E> struct Sb_01029e3c { virtual ~Sb_01029e3c() { delete loc; } virtual void v2(); virtual void v3(); virtual int v4(int c = -1); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_01029e3c mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_01029e3c* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_01029e3c(Un_01029e3c) {} Sb_01029e3c() : loc(new (*(Nt_01029e3c*)0) Lc_01029e3c) { init(); } };
template <class E> struct Fb_01029e3c : Sb_01029e3c<E> { Cx_01029e3c* cvt; E mc; bool wr; Mb_01029e3c st; bool cl; Fi_01029e3c* fi;
  Fb_01029e3c(Un_01029e3c u) : Sb_01029e3c<E>(u) {} explicit Fb_01029e3c(Fi_01029e3c* f) : Sb_01029e3c<E>() { ini(f, 0); } virtual ~Fb_01029e3c() { if (cl) close(); }
  E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_01029e3c seekoff(int off, int way, int); Ps_01029e3c seekpos(Ps_01029e3c p, int);
  static bool eqi(const int& a, const int& b) { return a == b; } bool endw();
  Fb_01029e3c* close() { Fb_01029e3c* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_01029e3c* f, int w) { static Mb_01029e3c sti; cl = w == 1; wr = false; Sb_01029e3c<E>::init(); if (f != 0) { Sb_01029e3c<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_01029e3c Fb_01029e3c<E>::seekoff(int off, int way, int) { Fz_01029e3c fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01029e3c(g_011bf480);
  rback(); return Ps_01029e3c(st, fp); }
template <class E> Ps_01029e3c Fb_01029e3c<E>::seekpos(Ps_01029e3c p, int) { Fz_01029e3c fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01029e3c(g_011bf480);
  st = p.st; rback(); return Ps_01029e3c(st, fp); }
template <class E> bool Fb_01029e3c<E>::endw() { if (cvt == 0 || !wr) return true;
  if (eqi(-1, this->v4())) return false;
  Bs<char> s(8, 0);
  for (;;) { char* d; switch (cvt->unsh(st, &*s.my(), &*s.my() + s.size(), d)) {
    case 0: wr = false;
    case 1: { u32 n = d - &*s.my(); if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return false; if (!wr) return true; if (n == 0) s.appendx(8, 0); break; }
    case 3: return true;
    default: return false; } } }
template bool Fb_01029e3c<wchar_t>::endw();
// as ._ZN11Fb_01029e3cIwE4endwEv 01029e3c
