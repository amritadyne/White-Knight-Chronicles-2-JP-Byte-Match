#define XS_FILL
#include "wkc2_xstring.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_01024760 {};
extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); int fn_00b90660(char, void*); int fn_00bbea7c(u16, void*); u32 fn_00b90a28(const void*, u32, u32, void*); }
inline void* operator new(__SIZE_TYPE__ n, const Nt_01024760&) throw() { return fn_00bb3234(n); }

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_01024760 { int k; Lk_01024760(int n) : k(n) { fn_00b97664(k); } ~Lk_01024760() { fn_00b975e8(k); } };
struct Mx_01024760 { void* m; Mx_01024760() __asm__("fn_00bb6b74"); ~Mx_01024760() __asm__("fn_00bb6af4"); };
struct Fc_01024760 { virtual ~Fc_01024760(); u32 r; Fc_01024760* dec() { Lk_01024760 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_01024760 : Fc_01024760 { char m[64]; };
struct Lc_01024760 { Lm_01024760* p; Lc_01024760() __asm__("fn_00bb2374"); ~Lc_01024760() throw() { if (p != 0) delete p->dec(); } };
struct Fi_01024760 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_01024760 g_01435080[3];
struct Mb_01024760 { u32 w; u16 a, b; };
struct Fz_01024760 { u32 a, b; u16 c, d; };
extern "C" { extern Fz_01024760 g_01552a78; extern Mb_01024760 g_0157f470; extern const int g_011bf480; }
struct Ps_01024760 { int off; Fz_01024760 fp; Mb_01024760 st; Ps_01024760(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_01024760(Mb_01024760 s, Fz_01024760 f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_01024760*); int fn_00bbe6f0(void*, Fz_01024760*); int fn_00b90958(void*, long, int); }
template <class E> struct Cx_01024760 { int outp(Mb_01024760& s, const E* a, const E* b, const E*& c, char* d, char* e, char*& f) const { return out(s, a, b, c, d, e, f); } virtual ~Cx_01024760(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int c5(); virtual int out(Mb_01024760&, const E*, const E*, const E*&, char*, char*, char*&) const; virtual int unshift(Mb_01024760&, char*, char*, char*&) const; int unsh(Mb_01024760& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };
enum Un_01024760 { noinit_01024760 };
template <class E> struct Sb_01024760 { virtual ~Sb_01024760() { delete loc; } virtual void v2(); virtual void v3(); virtual int v4(int c = -1); virtual int v5(int c); virtual void v6(); virtual int v7(); virtual int v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_01024760 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_01024760* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  E* pptr() const { return *ipn; } E* epptr() const { return *ipc; } E* pninc() { return (*ipn)++; } E* gptr0() const { return *ign; } E* egptr0() const { return *igc; } static int toi(const E& c) { return (unsigned char)c; } static bool eqi0(const int& a, const int& b) { return a == b; } void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_01024760(Un_01024760) {} Sb_01024760() : loc(new (*(Nt_01024760*)0) Lc_01024760) { init(); } };
template <class E> struct Fb_01024760 : Sb_01024760<E> { Cx_01024760<E>* cvt; E mc; bool wr; Mb_01024760 st; bool cl; Fi_01024760* fi;
  Fb_01024760(Un_01024760 u) : Sb_01024760<E>(u) {} explicit Fb_01024760(Fi_01024760* f) : Sb_01024760<E>() { ini(f, 0); } virtual ~Fb_01024760() { if (cl) close(); }
  E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  static bool putc(E c, Fi_01024760* f) { return fn_00b90660(c, f) != -1; } void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_01024760 seekoff(int off, int way, int); Ps_01024760 seekpos(Ps_01024760 p, int);
  bool endw(); static bool eqi(const int& a, const int& b) { return a == b; } virtual int v4(int c); virtual int v7();
  Fb_01024760* close() { Fb_01024760* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_01024760* f, int w) { static Mb_01024760 sti; cl = w == 1; wr = false; Sb_01024760<E>::init(); if (f != 0) { Sb_01024760<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_01024760 Fb_01024760<E>::seekoff(int off, int way, int) { Fz_01024760 fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01024760(g_011bf480);
  rback(); return Ps_01024760(st, fp); }
template <class E> Ps_01024760 Fb_01024760<E>::seekpos(Ps_01024760 p, int) { Fz_01024760 fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01024760(g_011bf480);
  st = p.st; rback(); return Ps_01024760(st, fp); }
template <class E> int Fb_01024760<E>::v7() { int m; if (this->gptr0() != 0 && this->gptr0() < this->egptr0()) return this->toi(*this->gptr0()); else if (this->eqi0(-1, m = this->v8())) return m; else { this->v5(m); return m; } }
template int Fb_01024760<char>::v7();
// as ._ZN11Fb_01024760IcE2v7Ev 01024760
