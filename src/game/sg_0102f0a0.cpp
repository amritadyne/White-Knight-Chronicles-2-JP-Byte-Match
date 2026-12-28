#include "wkc2.h"
typedef u16 E;
struct Sb_0102f0a0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0102f0a0 { Sb_0102f0a0* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_0102f0a0*)this)->b = 0; else ((Ii_0102f0a0*)this)->val = (E)m; ((Ii_0102f0a0*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  Ii_0102f0a0& operator++() { inc(); return *this; } };
union Uo_0102f0a0 { int i; u32 u; };
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_0102f0a0(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_0102f0a0(&w, &c, 1, &s, cv); return w; }
struct Tg_0102f0a0 { void* v; u32 r; void* p8[3]; void* cv; int getint(Ii_0102f0a0& f, Ii_0102f0a0& l, int lo, int hi, int& v) const __asm__("fn_0102dda8");
  Ii_0102f0a0 do_get_time(Ii_0102f0a0 f, Ii_0102f0a0 l, void* io, int* st, int* t) const; };
Ii_0102f0a0 Tg_0102f0a0::do_get_time(Ii_0102f0a0 f, Ii_0102f0a0 l, void* io, int* st, int* t) const {
  const E co = mk(':', cv);
  *st = getint(f, l, 0, 23, t[2]) | *st;
  if (*st == 0 && *f == co) { ++f; *st = getint(f, l, 0, 59, t[1]) | *st; } else *st |= 2;
  if (*st == 0 && *f == co) { ++f; { Uo_0102f0a0 o; o.i = getint(f, l, 0, 59, t[0]); *st |= o.u; } } else *st |= 2;
  return f;
}
// as ._ZNK11Tg_0102f0a011do_get_timeE11Ii_0102f0a0S0_PvPiS2_ 0102f0a0
