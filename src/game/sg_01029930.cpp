#define XS_FILL
#define XS_FILLT
#include "wkc2_xstring.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_01029930 {};
extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); int fn_00b90660(char, void*); int fn_00bbea7c(u16, void*); u32 fn_00b90a28(const void*, u32, u32, void*); }
inline void* operator new(__SIZE_TYPE__ n, const Nt_01029930&) throw() { return fn_00bb3234(n); }

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_01029930 { int k; Lk_01029930(int n) : k(n) { fn_00b97664(k); } ~Lk_01029930() { fn_00b975e8(k); } };
struct Mx_01029930 { void* m; Mx_01029930() __asm__("fn_00bb6b74"); ~Mx_01029930() __asm__("fn_00bb6af4"); };
struct Fc_01029930 { virtual ~Fc_01029930(); u32 r; Fc_01029930* dec() { Lk_01029930 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_01029930 : Fc_01029930 { char m[64]; };
struct Lc_01029930 { Lm_01029930* p; Lc_01029930() __asm__("fn_00bb2374"); ~Lc_01029930() throw() { if (p != 0) delete p->dec(); } };
struct Fi_01029930 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_01029930 g_01435080[3];
struct Mb_01029930 { u32 w; u16 a, b; };
struct Fz_01029930 { u32 a, b; u16 c, d; };
extern "C" { extern Fz_01029930 g_01552a78; extern Mb_01029930 g_0157f470; extern const int g_011bf480; }
struct Ps_01029930 { int off; Fz_01029930 fp; Mb_01029930 st; Ps_01029930(int o) : off(o), fp(g_01552a78), st(g_0157f470) {} Ps_01029930(Mb_01029930 s, Fz_01029930 f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz_01029930*); int fn_00bbe6f0(void*, Fz_01029930*); int fn_00b90958(void*, long, int); }
template <class E> struct Cx_01029930 { int outp(Mb_01029930& s, const E* a, const E* b, const E*& c, char* d, char* e, char*& f) const { return out(s, a, b, c, d, e, f); } virtual ~Cx_01029930(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int c5(); virtual int out(Mb_01029930&, const E*, const E*, const E*&, char*, char*, char*&) const; virtual int unshift(Mb_01029930&, char*, char*, char*&) const; int unsh(Mb_01029930& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };
enum Un_01029930 { noinit_01029930 };
template <class E> struct Sb_01029930 { virtual ~Sb_01029930() { delete loc; } virtual void v2(); virtual void v3(); virtual int v4(int c = -1); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_01029930 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_01029930* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  E* pptr() const { return *ipn; } E* epptr() const { return *ipc; } E* pninc() { return (*ipn)++; } void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_01029930(Un_01029930) {} Sb_01029930() : loc(new (*(Nt_01029930*)0) Lc_01029930) { init(); } };
template <class E> struct Fb_01029930 : Sb_01029930<E> { Cx_01029930<E>* cvt; E mc; bool wr; Mb_01029930 st; bool cl; Fi_01029930* fi;
  Fb_01029930(Un_01029930 u) : Sb_01029930<E>(u) {} explicit Fb_01029930(Fi_01029930* f) : Sb_01029930<E>() { ini(f, 0); } virtual ~Fb_01029930() { if (cl) close(); }
  E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  static bool putc(E c, Fi_01029930* f) { return fn_00bbea7c(c, f) != -1; } void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps_01029930 seekoff(int off, int way, int); Ps_01029930 seekpos(Ps_01029930 p, int);
  bool endw(); static int ne(const int& m) { return m != -1 ? m : !-1; } static bool eqi(const int& a, const int& b) { return a == b; } virtual int v4(int c);
  Fb_01029930* close() { Fb_01029930* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_01029930* f, int w) { static Mb_01029930 sti; cl = w == 1; wr = false; Sb_01029930<E>::init(); if (f != 0) { Sb_01029930<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); } fi = f; st = sti; cvt = 0; } };
template <class E> Ps_01029930 Fb_01029930<E>::seekoff(int off, int way, int) { Fz_01029930 fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01029930(g_011bf480);
  rback(); return Ps_01029930(st, fp); }
template <class E> Ps_01029930 Fb_01029930<E>::seekpos(Ps_01029930 p, int) { Fz_01029930 fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps_01029930(g_011bf480);
  st = p.st; rback(); return Ps_01029930(st, fp); }
template <class E> int Fb_01029930<E>::v4(int m) { if (eqi(-1, m)) return ne(m);
  else if (this->pptr() != 0 && this->pptr() < this->epptr()) { *this->pninc() = (E)m; return m; }
  else if (fi == 0) return -1;
  else if (cvt == 0) return putc((E)m, fi) ? m : -1;
  else { const E ch = (E)m; const E* src; char* d; Bs<char> s(8, 0);
  for (;;) { switch (cvt->outp(st, &ch, &ch + 1, src, &*s.my(), &*s.my() + s.size(), d)) {
    case 1: case 0: { u32 n = d - &*s.my(); if (0 < n && n != fn_00b90a28(&*s.my(), 1, n, fi)) return -1; wr = true; if (src != &ch) return m;
      if (0 < n) ; else if (s.size() < 32) s.appendy(8, 0); else return -1; break; }
    case 3: return putc(ch, fi) ? m : -1;
    default: return -1; } } } }
template int Fb_01029930<wchar_t>::v4(int);
// as ._ZN11Fb_01029930IwE2v4Ei 01029930
