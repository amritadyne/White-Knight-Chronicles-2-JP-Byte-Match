#include "wkc2.h"
typedef u16 E;
struct Sb_0102dda8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0102dda8 { mutable Sb_0102dda8* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  E peek() const { Ii_0102dda8* t = (Ii_0102dda8*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_0102dda8& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0102dda8& r) const { return !eq(r); }
  Ii_0102dda8& operator++() { inc(); return *this; } };

extern "C" int sto_0102dda8(const char* s, char** e, int base, int* err) __asm__("fn_00b93d04");

struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_0102dda8(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_0102dda8(&w, &c, 1, &s, cv); return w; }
struct Tg_0102dda8 { void* v; u32 r; int pad[3]; void* cv; u32 getint(Ii_0102dda8& f, Ii_0102dda8& l, int lo, int hi, int& v) const; };
u32 Tg_0102dda8::getint(Ii_0102dda8& f, Ii_0102dda8& l, int lo, int hi, int& v) const {
  E a_, b_; char ac[32]; char* ep; int er; char* p = ac; const E& Z = mk('0', cv);
  if (f.ne(l)) { if ((a_ = *f, b_ = mk('+', cv), a_ == b_)) { *p++ = '+'; ++f; } else if ((a_ = *f, b_ = mk('-', cv), a_ == b_)) { *p++ = '-'; ++f; } }
  bool sd = false;
  for (; f.ne(l) && *f == Z; ++f) sd = true;
  if (sd) *p++ = '0';
  for (char* const pe = &ac[31]; f.ne(l) && *f >= Z && *f <= Z + 9; ++f, sd = true) { *p = (char)(*f - Z + '0'); if (p < pe) ++p; }
  if (!sd) p = ac;
  *p = 0;
  er = 0; int an = sto_0102dda8(ac, &ep, 10, &er);
  u32 st = 0;
  if (f.eq(l)) st |= 1;
  if (ep == ac || er != 0 || an < lo || hi < an) st |= 2; else v = an;
  return st;
}
// as ._ZNK11Tg_0102dda86getintER11Ii_0102dda8S1_iiRi 0102dda8
