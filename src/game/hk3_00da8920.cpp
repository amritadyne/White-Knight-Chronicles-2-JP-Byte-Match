#include "wkc2.h"
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Sh; struct Bd; struct In; struct Mgr; struct Ow;
struct Ct { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual const Sh* gs(u32 k, char* b) const; };
struct Sh { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual const Ct* gc() const; u32 x4, x8; int ty; };
struct Bd { const Sh* s; u32 k; const void* m; const Bd* p; Bd(const Bd* q) : m(q->m), p(q) {} Bd(const Sh* a, u32 b, const Bd* q) : s(a), k(b), m(q->m), p(q) {} const Sh* gs() const { return s; } void set(const Sh* a, u32 b) { s = a; k = b; } };
struct Bf { char c[256]; } __attribute__((aligned(16)));
struct Fl { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual hkBool en(const In& i, const Bd& a, const Bd& b, const Ct& c, u32 k) const; };
struct Ag { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void cl(Ow& o); virtual void uf(const Bd& a, const Bd& b, const In& i, Ow& o); };
typedef Ag* (*Cf)(const Bd& a, const Bd& b, const In& i, Mgr* m);
struct Af { Cf c; u32 z[4]; };
struct Ds;
struct In { const Ds* d; u32 z[11]; const Fl* f; u32 y[7]; int pr; };
struct Ds { char z[416]; u8 t0[32][32]; u8 t1[32][32]; Af f[64]; Ag* nw(const Bd& a, const Bd& b, const In& i, Mgr* m) const { const int x = a.s->ty; const int y = b.s->ty; int t; if (i.pr) t = t1[x][y]; else t = t0[x][y]; Cf q = f[t].c; return q(a, b, i, m); } int gt0(int x, int y) const { return t0[x][y]; } int gt1(int x, int y) const { return t1[x][y]; } Cf gc(int t) const { return f[t].c; } };
static inline Ag* nwf(const Bd& a, const Bd& b, const In& i, Mgr* m) { return i.d->nw(a, b, i, m); }
static inline const Ct* gct(const Bd& b) { return b.s->gc(); }
static inline const Ct* ctof(const Sh* s) { return s->gc(); }
Ag* gn() __asm__("fn_00dd30e4");
struct En { u32 k; u32 x; Ag* a; };
template<class T> struct Ar { T* d; int n; int c; };
struct X { virtual void v0(); u32 x4; Mgr* m; Ar<En> v; void xg(const Bd& b, const Bd& a, const In& i, Ow& o) __asm__("xg"); };
void X::xg(const Bd& b, const Bd& a, const In& i, Ow& o) {
    Ar<En>& w = v; const Ct* c = b.s->gc();

  for (int j = 0; j < w.n; j++) {
    char bf[256] __attribute__((aligned(16))); const Sh* s = c->gs(w.d[j].k, bf); Bd nb(&b); nb.set(s, w.d[j].k);
    if (i.f->en(i, a, b, *c, w.d[j].k)) {
      if (w.d[j].a == gn()) w.d[j].a = nwf(a, nb, i, m);
      else w.d[j].a->uf(a, nb, i, o);
    } else if (w.d[j].a != gn()) { w.d[j].a->cl(o); w.d[j].a = gn(); }
  }
}
// as .xg 00da8920
