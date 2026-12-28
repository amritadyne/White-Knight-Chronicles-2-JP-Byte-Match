#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_FILLG 2
#define XS_TIDY_CALL
#include "wkc2.h"
#include "wkc2_xstring.h"
typedef char E;
struct Sb_0104e458 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline char tc(int c) { return (char)c; } static inline char tcr(const int& c) { return (char)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0104e458 { mutable Sb_0104e458* b; mutable bool got; mutable E val;
  E peek() const { Ii_0104e458* t = (Ii_0104e458*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_0104e458& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0104e458& r) const { return !eq(r); }
  Ii_0104e458& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
static inline int gl(Ii_0104e458& f, Ii_0104e458& l, u32 nf, const E* p) {
  {
    /* dead statements: they shift the value numbering, and with it the order of compares */
    { const u32& n_ = nf; int k_ = n_ + 1; k_++; }
    const E& f0 = p[0];
    for (u32 o = 0; p[o] != (E)0; ++o) if (f0 == p[o]) ++nf;
  }
  Bs<char> s(nf, 0);
  int an = -2;
{ int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; }   for (u32 col = 1; ; ++col, ++f, an = -1) {
    bool pre = false;
    u32 o = 0, fi = 0;
    for (; fi < nf; ++fi) {
      for (; p[o] != (E)0 && p[0] != p[o]; ++o) ;
      { int k_ = nf + 1; k_++; }
      if (s.at(fi) != 0) o += s.at(fi);
      else if (p[o += col] == p[0] || p[o] == (E)0) { s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi; }
      else if (f.eq(l) || p[o] != *f) s.at(fi) = (char)(col < 127 ? col : 127);
      else pre = true;
    }
    if (!pre || f.eq(l)) break;
  }
  return an;
}
struct Iob_ { u32 a; }; struct Tm { int sec, min, hour, mday, mon, year, wday, yday, isdst; };
struct Tg_0104e458 { void* v; u32 r; const E* days; const E* mons; int dor; void* cv; Ii_0104e458 get(Ii_0104e458 f, Ii_0104e458 l, const Iob_& io, int& st, Tm* t) const; };
Ii_0104e458 Tg_0104e458::get(Ii_0104e458 f, Ii_0104e458 l, const Iob_& io, int& st, Tm* t) const {
  int n = gl(f, l, 0, days);
  if (n < 0) st |= 2; else t->wday = n >> 1;
  return f;
}
// as ._ZNK11Tg_0104e4583getE11Ii_0104e458S0_RK4Iob_RiP2Tm 0104e458
