#define XS_FILL
#include "wkc2_xstring.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_010259a0 {};
extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); int fn_00bbe56c(void*); int fn_00bbf984(char, void*); int fn_00bbeee4(void*); int fn_00b90660(char, void*); int fn_00bbea7c(u16, void*); u32 fn_00b90a28(const void*, u32, u32, void*); }
inline void* operator new(__SIZE_TYPE__ n, const Nt_010259a0&) throw() { return fn_00bb3234(n); }

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_010259a0 { int k; Lk_010259a0(int n) : k(n) { fn_00b97664(k); } ~Lk_010259a0() { fn_00b975e8(k); } };
struct Mx_010259a0 { void* m; Mx_010259a0() __asm__("fn_00bb6b74"); ~Mx_010259a0() __asm__("fn_00bb6af4"); };
struct Fc_010259a0 { virtual ~Fc_010259a0(); u32 r; Fc_010259a0* dec() { Lk_010259a0 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_010259a0 : Fc_010259a0 { char m[64]; };
struct Lc_010259a0 { Lm_010259a0* p; Lc_010259a0() __asm__("fn_00bb2374"); ~Lc_010259a0() throw() { if (p != 0) delete p->dec(); } };
struct Fi_010259a0 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_010259a0 g_01435080[3];
struct Mb_010259a0 { u32 w; u16 a, b; };
struct Fz_010259a0 { u32 a, b; u16 c, d; };
extern "C" { extern Fz_010259a0 g_01552a78; extern Mb_010259a0 g_0157f470; extern const int g_011bf480; }
struct Ps_010259a0 { int off; Fz_010259a0 fp; Mb_010259a0 st; Ps_010259a0(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_010259a0(Mb_010259a0 s, Fz_010259a0 f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_010259a0*); int fn_00bbe6f0(void*, Fz_010259a0*); int fn_00b90958(void*, long, int); }
template <class E> struct Cx_010259a0 { int outp(Mb_010259a0& s, const E* a, const E* b, const E*& c, char* d, char* e, char*& f) const { return out(s, a, b, c, d, e, f); } virtual ~Cx_010259a0(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int in(Mb_010259a0&, const char*, const char*, const char*&, E*, E*, E*&) const; int inp(Mb_010259a0& s, const char* a, const char* b, const char*& c, E* d, E* e, E*& f) const { return in(s, a, b, c, d, e, f); } virtual int out(Mb_010259a0&, const E*, const E*, const E*&, char*, char*, char*&) const; virtual int unshift(Mb_010259a0&, char*, char*, char*&) const; int unsh(Mb_010259a0& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };
enum Un_010259a0 { noinit_010259a0 };
template <class E> struct Sb_010259a0 { virtual ~Sb_010259a0() { delete loc; } virtual void v2(); virtual void v3(); virtual int v4(int c = -1); virtual void v5(); virtual void v6(); virtual void v7(); virtual int v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_010259a0 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_010259a0* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  E* pptr() const { return *ipn; } E* epptr() const { return *ipc; } E* gptr0() const { return *ign; } E* egptr0() const { return *igc; } E* gninc() { E* q = (*ign)++; ++*sa; ++*sb; return q; } E* pninc() { return (*ipn)++; } void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_010259a0(Un_010259a0) {} Sb_010259a0() : loc(new (*(Nt_010259a0*)0) Lc_010259a0) { init(); } };
template <class E> struct Fb_010259a0 : Sb_010259a0<E> { Cx_010259a0<E>* cvt; E mc; bool wr; Mb_010259a0 st; bool cl; Fi_010259a0* fi;
  Fb_010259a0(Un_010259a0 u) : Sb_010259a0<E>(u) {} explicit Fb_010259a0(Fi_010259a0* f) : Sb_010259a0<E>() { ini(f, 0); } virtual ~Fb_010259a0() { if (cl) close(); }
  E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  static bool putc(E c, Fi_010259a0* f) { return fn_00b90660(c, f) != -1; } static bool getc(E& c, Fi_010259a0* f) { int m = fn_00bbe56c(f); if (m == -1) return false; else { c = (E)m; return true; } } static int toi(const E& c) { return (unsigned char)c; } void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_010259a0 seekoff(int off, int way, int); Ps_010259a0 seekpos(Ps_010259a0 p, int);
  bool endw(); static bool eqi(const int& a, const int& b) { return a == b; } virtual int v4(int c); virtual int v8();
  Fb_010259a0* close() { Fb_010259a0* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_010259a0* f, int w) { static Mb_010259a0 sti; cl = w == 1; wr = false; Sb_010259a0<E>::init(); if (f != 0) { Sb_010259a0<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_010259a0 Fb_010259a0<E>::seekoff(int off, int way, int) { Fz_010259a0 fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_010259a0(g_011bf480);
  rback(); return Ps_010259a0(st, fp); }
template <class E> Ps_010259a0 Fb_010259a0<E>::seekpos(Ps_010259a0 p, int) { Fz_010259a0 fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_010259a0(g_011bf480);
  st = p.st; rback(); return Ps_010259a0(st, fp); }
template <class E> int Fb_010259a0<E>::v8() { if (this->gptr0() != 0 && this->gptr0() < this->egptr0()) return toi(*this->gninc());
  else if (fi == 0) return -1;
  else if (cvt == 0) { E ch; return getc(ch, fi) ? toi(ch) : -1; }
  else { Bs<char> s; for (;;) { E ch, *d; const char* q; int nl; int m = fn_00bbe56c(fi); if (m == -1) return -1;
    s.appendx(1, (char)m);
    switch (cvt->inp(st, &*s.my(), &*s.my() + s.size(), q, &ch, &ch + 1, d)) {
    case 1: case 0: if (d != &ch) { for (nl = (int)(&*s.my() + s.size() - q); 0 < nl;) fn_00bbf984(q[--nl], fi); return toi(ch); } else s.erase(0, q - &*s.my()); break;
    case 3: if (s.size() < sizeof(E)) break; fn_00b90ec8((char*)&ch, &*s.my(), sizeof(E)); return toi(ch);
    default: return -1; } } } }
template int Fb_010259a0<char>::v8();
// as ._ZN11Fb_010259a0IcE2v8Ev 010259a0
