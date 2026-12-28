#include "wkc2.h"
typedef char E;
struct Sb_0104beb8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline char tc(int c) { return (char)c; } static inline char tcr(const int& c) { return (char)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0104beb8 { mutable Sb_0104beb8* b; mutable bool got; mutable E val;
  E peek() const { Ii_0104beb8* t = (Ii_0104beb8*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_0104beb8& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0104beb8& r) const { return !eq(r); }
  Ii_0104beb8& operator++() { inc(); return *this; } };

extern "C" int sto_0104beb8(const char* s, char** e, int base, int* err) __asm__("fn_00b93d04");

struct Tg_0104beb8 { void* v; u32 r; int pad[3]; void* cv; u32 getint(Ii_0104beb8& f, Ii_0104beb8& l, int lo, int hi, int& v) const; };
u32 Tg_0104beb8::getint(Ii_0104beb8& f, Ii_0104beb8& l, int lo, int hi, int& v) const {
  char ac[32]; char* ep; int er; char* p = ac;
  if (f.ne(l)) { if (*f == '+') { *p++ = '+'; ++f; } else if (*f == '-') { *p++ = '-'; ++f; } }
  bool sd = false;
  for (; f.ne(l) && *f == '0'; ++f) sd = true;
  if (sd) *p++ = '0';
  for (char* const pe = &ac[31]; f.ne(l) && '0' <= *f && *f <= '9'; ++f, sd = true) { *p = *f; if (p < pe) ++p; }
  if (!sd) p = ac;
  *p = 0;
  er = 0; int an = sto_0104beb8(ac, &ep, 10, &er);
  u32 st = 0;
  if (f.eq(l)) st |= 1;
  if (ep == ac || er != 0 || an < lo || hi < an) st |= 2; else v = an;
  return st;
}
// as ._ZNK11Tg_0104beb86getintER11Ii_0104beb8S1_iiRi 0104beb8
