#include "wkc2.h"
#define XS_AI __attribute__((always_inline))
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_DTD
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
struct Sb_01037570 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01037570 { Sb_01037570* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_01037570*)this)->b = 0; else ((Ii_01037570*)this)->val = (E)m; ((Ii_01037570*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_01037570& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  Ii_01037570& operator++() { inc(); return *this; } };

extern "C" double sto_01037570(const char* s, char** e, int p, int* err) __asm__("fn_00ba5830");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01037570(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_01037570(&w, &c, 1, &s, cv); return w; }
/* dead code: only its size counts, against the limit on inlining into one function */
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ }
struct Mg_01037570 { void* v; u32 r; void* cv;
  Bs<E> getm(Ii_01037570& f, Ii_01037570& l, bool i, void* io) const __asm__("fn_01034b60");
  Ii_01037570 do_get(Ii_01037570 f, Ii_01037570 l, bool i, void* io, int* st, double& v) const; };
Ii_01037570 Mg_01037570::do_get(Ii_01037570 f, Ii_01037570 l, bool i, void* io, int* st, double& v) const {
  pad_((u32)io);
  Bs<E> s = getm(f, l, i, io);
  if (f.eq(l)) *st |= 1;
  if (s.size() == 0) *st |= 2; else { E Z = mk('0', cv); Bs<char> t; t.reserve(s.size()); u32 k = 0; if (s.at(0) < Z || Z + 9 < s.at(0)) { t.appendi(1, '-'); k = 1; } for (; k < s.size(); ++k) t.appendi(1, (char)(s.at(k) - Z + '0')); const char* b = t.my(); char* ep; int er = 0; double x = sto_01037570(b, &ep, 0, &er); if (ep == b || er != 0) *st |= 2; else v = x; }
  return f;
}
// as ._ZNK11Mg_010375706do_getE11Ii_01037570S0_bPvPiRd 01037570
