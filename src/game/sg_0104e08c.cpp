#include "wkc2.h"
typedef char E;
struct Sb_0104e08c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0104e08c { Sb_0104e08c* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_0104e08c*)this)->b = 0; else ((Ii_0104e08c*)this)->val = (E)m; ((Ii_0104e08c*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  Ii_0104e08c& operator++() { inc(); return *this; } };
union Uo_0104e08c { int i; u32 u; };
struct Tg_0104e08c { void* v; u32 r; int getint(Ii_0104e08c& f, Ii_0104e08c& l, int lo, int hi, int& v) const __asm__("fn_0104beb8");
  Ii_0104e08c do_get_time(Ii_0104e08c f, Ii_0104e08c l, void* io, int* st, int* t) const; };
Ii_0104e08c Tg_0104e08c::do_get_time(Ii_0104e08c f, Ii_0104e08c l, void* io, int* st, int* t) const {
  *st = getint(f, l, 0, 23, t[2]) | *st;
  if (*st == 0 && *f == ':') { ++f; *st = getint(f, l, 0, 59, t[1]) | *st; } else *st |= 2;
  if (*st == 0 && *f == ':') { ++f; { Uo_0104e08c o; o.i = getint(f, l, 0, 59, t[0]); *st |= o.u; } } else *st |= 2;
  return f;
}
// as ._ZNK11Tg_0104e08c11do_get_timeE11Ii_0104e08cS0_PvPiS2_ 0104e08c
