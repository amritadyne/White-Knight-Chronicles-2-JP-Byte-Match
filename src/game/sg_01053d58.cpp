#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
struct Sb_01053d58 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01053d58 { Sb_01053d58* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_01053d58*)this)->b = 0; else ((Ii_01053d58*)this)->val = (E)m; ((Ii_01053d58*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_01053d58& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  Ii_01053d58& operator++() { inc(); return *this; } };


struct Mg_01053d58 { void* v; u32 r; void* cv;
  Bs<E> getm(Ii_01053d58& f, Ii_01053d58& l, bool i, void* io) const __asm__("fn_01051358");
  Ii_01053d58 do_get(Ii_01053d58 f, Ii_01053d58 l, bool i, void* io, int* st, Bs<E>& v) const; };
Ii_01053d58 Mg_01053d58::do_get(Ii_01053d58 f, Ii_01053d58 l, bool i, void* io, int* st, Bs<E>& v) const {
  Bs<E> s = getm(f, l, i, io);
  if (f.eq(l)) *st |= 1;
  if (s.size() == 0) *st |= 2; else v = s;
  return f;
}
// as ._ZNK11Mg_01053d586do_getE11Ii_01053d58S0_bPvPiR2BsIcE 01053d58
