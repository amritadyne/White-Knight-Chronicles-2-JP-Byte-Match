#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_FILLG 1
#include "wkc2.h"
#include "wkc2_xstring.h"
typedef u16 E;
struct Sb_0102fb0c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0102fb0c { mutable Sb_0102fb0c* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  E peek() const { Ii_0102fb0c* t = (Ii_0102fb0c*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_0102fb0c& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0102fb0c& r) const { return !eq(r); }
  Ii_0102fb0c& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
int gl_0102fb0c(Ii_0102fb0c& f, Ii_0102fb0c& l, u32 nf, const E* p) {
  for (int o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;
  Bs<char> s(nf, 0);
  int an = -2;
{ int k_ = nf + 1; k_++; } { int k_ = nf + 1; k_++; } { int k_ = nf + 1; k_++; }   for (u32 col = 1; ; ++col, ++f, an = -1) {
    bool pre = false;
    u32 o = 0, fi = 0;
    for (; fi < nf; ++fi) {
      for (; p[o] != (E)0 && p[o] != p[0]; ++o) ;
      if (s.at(fi) != 0) o += s.at(fi);
      else if (p[o += col] == p[0] || p[o] == (E)0) { s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi; }
      else if (f.eq(l) || p[o] != *f) s.at(fi) = (char)(col < 127 ? col : 127);
      else pre = true;
    }
    if (!pre || f.eq(l)) break;
  }
  return an;
}
// as ._Z11gl_0102fb0cR11Ii_0102fb0cS0_jPKt 0102fb0c
