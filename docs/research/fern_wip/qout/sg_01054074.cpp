#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_DTJ
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
struct Sb_01054074 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01054074 { Sb_01054074* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_01054074*)this)->b = 0; else ((Ii_01054074*)this)->val = (E)m; ((Ii_01054074*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_01054074& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  Ii_01054074& operator++() { inc(); return *this; } };

extern "C" double sto_01054074(const char* s, char** e, int p, int* err) __asm__("fn_00ba5830");
/* dead code: only its size counts, against the limit on inlining into one function */
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P1_ }
struct Mg_01054074 { void* v; u32 r; void* cv;
  Bs<E> getm(Ii_01054074& f, Ii_01054074& l, bool i, void* io) const __asm__("fn_01051358");
  Ii_01054074 do_get(Ii_01054074 f, Ii_01054074 l, bool i, void* io, int* st, double& v) const; };
Ii_01054074 Mg_01054074::do_get(Ii_01054074 f, Ii_01054074 l, bool i, void* io, int* st, double& v) const {
  pad_((u32)io);
  Bs<E> s = getm(f, l, i, io);
  if (f.eq(l)) *st |= 1;
  if (s.size() == 0) *st |= 2; else { Bs<char> t; t.reserve(s.size()); u32 k; k = 0; if (s.at(0) < '0' || '9' < s.at(0)) { t.appendi(1, '-'); k = 1; } for (; k < s.size(); ++k) t.appendi(1, s.at(k)); const char* b = t.my(); char* ep; int er = 0; double x = sto_01054074(b, &ep, 0, &er); if (ep == b || er != 0) *st |= 2; else v = x; }
  return f;
}
// as ._ZNK11Mg_010540746do_getE11Ii_01054074S0_bPvPiRd 01054074
