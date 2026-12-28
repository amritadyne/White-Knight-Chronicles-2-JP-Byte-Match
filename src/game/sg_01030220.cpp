#include "wkc2.h"
typedef u16 E;
struct Sb_01030220 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01030220 { mutable Sb_01030220* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  E peek() const { Ii_01030220* t = (Ii_01030220*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void incx() __asm__("fn_0102b48c");
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_01030220& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_01030220& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_01030220& r) const { return !eqx(r); }
  Ii_01030220& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }struct Tm_01030220 { int s, m, h, md, mo, y; };
struct Io_01030220 { int x; };
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { void* a; void* b; };
extern "C" int m2w(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, const Cv& cv) { u16 w = 0; Mb s; m2w(&w, &c, 1, &s, cv.a); return w; }
enum Is { goodbit = 0, eofbit = 1, failbit = 2, badbit = 4 };
static inline Is& operator|=(Is& a, Is b) { return a = (Is)((int)a | (int)b); }

struct Fc { u32 r; Fc(); virtual ~Fc(); };
struct Tg_01030220 : Fc { int od[3]; Cv cv; 
  virtual int do_date_order() const; virtual Ii_01030220 do_get_time(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const; virtual Ii_01030220 do_get_date(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const;
  virtual Ii_01030220 do_get_weekday(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const; virtual Ii_01030220 do_get_monthname(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const; virtual Ii_01030220 do_get_year(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const;
  int date_order() const { return do_date_order(); }
  Ii_01030220 get_monthname(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const { return do_get_monthname(f, l, io, st, t); }
  Ii_01030220 get_year(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const { return do_get_year(f, l, io, st, t); }
  Is getint(Ii_01030220& f, Ii_01030220& l, int lo, int hi, int& v) const __asm__("fn_0102dda8");
};
Ii_01030220 Tg_01030220::do_get_date(Ii_01030220 f, Ii_01030220 l, Io_01030220& io, Is& st, Tm_01030220* t) const {
  const E e0 = mk('0', cv);
  const E co = mk(':', cv);
  const E cm = mk(',', cv);
  const E sl = mk('/', cv);
  const E sp = mk(' ', cv);
  int o = date_order();
  if (o == 0) o = 2;
  if (*f < e0 || e0 + 9 < *f) { f = get_monthname(f, l, io, st, t); o = 2; } else {
    if (o == 2) { st |= getint(f, l, 1, 12, t->mo); --t->mo; }
    else if (o == 1) st |= getint(f, l, 1, 31, t->md);
    else f = get_year(f, l, io, st, t);
  }
  if (st == 0) { for (; *f == sp; ++f) ; if (*f == co || *f == cm || *f == sl) ++f; for (; *f == sp; ++f) ; }
  if (st != 0) ;
  else if (*f < e0 || e0 + 9 < *f) {
    if (o == 2) st |= failbit;
    else { f = get_monthname(f, l, io, st, t); if (o == 4) o = 3; }
  } else {
    if (o == 1 || o == 3) { st |= getint(f, l, 1, 12, t->mo); --t->mo; }
    else st |= getint(f, l, 1, 31, t->md);
  }
  if (st == 0) { for (; *f == sp; f.incx()) ; if (*f == co || *f == cm || *f == sl) f.incx(); for (; *f == sp; ++f) ; }
  if (st != 0) ;
  else if (*f < e0 || e0 + 9 < *f) {
    if (o == 4) f = get_monthname(f, l, io, st, t);
    else st |= failbit;
  } else {
    if (o == 4) { st |= getint(f, l, 1, 12, t->mo); --t->mo; }
    else if (o == 3) st |= getint(f, l, 1, 31, t->md);
    else f = get_year(f, l, io, st, t);
  }
  if (f.eq(l)) st |= eofbit;
  return f;
}
// as ._ZNK11Tg_0103022011do_get_dateE11Ii_01030220S0_R11Io_01030220R2IsP11Tm_01030220 01030220
