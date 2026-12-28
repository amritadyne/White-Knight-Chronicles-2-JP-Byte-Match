#include "wkc2.h"
typedef char E;
struct Sb_0104cc04 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ib_0104cc04 {};
struct Ii_0104cc04 : Ib_0104cc04 { mutable Sb_0104cc04* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  E peek() const { Ii_0104cc04* t = (Ii_0104cc04*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_0104cc04& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_0104cc04& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0104cc04& r) const { return !eqx(r); }
  Ii_0104cc04& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }struct Tm_0104cc04 { int s, m, h, md, mo, y; };
struct Io_0104cc04 { int x; };
enum Is { goodbit = 0, eofbit = 1, failbit = 2, badbit = 4 };
static inline Is& operator|=(Is& a, Is b) { return a = (Is)((int)a | (int)b); }

struct Tg_0104cc04 { 
  virtual ~Tg_0104cc04(); virtual int do_date_order() const; virtual Ii_0104cc04 do_get_time(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const; virtual Ii_0104cc04 do_get_date(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const;
  virtual Ii_0104cc04 do_get_weekday(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const; virtual Ii_0104cc04 do_get_monthname(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const; virtual Ii_0104cc04 do_get_year(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const;
  int date_order() const { return do_date_order(); }
  Ii_0104cc04 get_monthname(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const { return do_get_monthname(f, l, io, st, t); }
  Ii_0104cc04 get_year(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const { return do_get_year(f, l, io, st, t); }
  Is getint(Ii_0104cc04& f, Ii_0104cc04& l, int lo, int hi, int& v) const __asm__("fn_0104beb8");
};
Ii_0104cc04 Tg_0104cc04::do_get_date(Ii_0104cc04 f, Ii_0104cc04 l, Io_0104cc04& io, Is& st, Tm_0104cc04* t) const {
  int o = date_order();
  if (o == 0) o = 2;
  if (!('0' <= *f && *f <= '9')) { f = get_monthname(f, l, io, st, t); o = 2; } else {
    if (o == 2) { st |= getint(f, l, 1, 12, t->mo); --t->mo; }
    else if (o == 1) st |= getint(f, l, 1, 31, t->md);
    else f = get_year(f, l, io, st, t);
  }
  if (st == 0) { for (; *f == ' '; ++f) ; if (*f == ':' || *f == ',' || *f == '/') ++f; for (; *f == ' '; ++f) ; }
  if (st != 0) ;
  else if (!('0' <= *f && *f <= '9')) {
    if (o == 2) st |= failbit;
    else { f = get_monthname(f, l, io, st, t); if (o == 4) o = 3; }
  } else {
    if (o == 1 || o == 3) { st |= getint(f, l, 1, 12, t->mo); --t->mo; }
    else st |= getint(f, l, 1, 31, t->md);
  }
  if (st == 0) { for (; *f == ' '; ++f) ; if (*f == ':' || *f == ',' || *f == '/') ++f; for (; *f == ' '; ++f) ; }
  if (st != 0) ;
  else if (!('0' <= *f && *f <= '9')) {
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
// as ._ZNK11Tg_0104cc0411do_get_dateE11Ii_0104cc04S0_R11Io_0104cc04R2IsP11Tm_0104cc04 0104cc04
