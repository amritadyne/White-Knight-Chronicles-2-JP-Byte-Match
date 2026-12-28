#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_APS
#define XS_FILLG 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_0103f628 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0103f628 { Sb_0103f628* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_0103f628*)this)->b = 0; else ((Ii_0103f628*)this)->val = (E)m; ((Ii_0103f628*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_0103f628& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  Ii_0103f628& operator++() { inc(); return *this; } };

struct Pf_0103f628 : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_0103f628& uf_0103f628(const Lo& l) __asm__("fn_01039114");
int gl_0103f628(Ii_0103f628& f, Ii_0103f628& l, u32 nf, const E* p) __asm__("fn_0102fb0c");
extern "C" unsigned long stou_0103f628(const char* s, char** e, int base, int* err) __asm__("fn_00b966a4");
struct Ng_0103f628 { void* v; u32 r; void* cv; int gi(char* a, Ii_0103f628& f, Ii_0103f628& l, u32 fl, const Lo& lo) const __asm__("fn_0103d110"); Ii_0103f628 do_get(Ii_0103f628 f, Ii_0103f628 l, Ios& io, int& st, bool& v) const; };
Ii_0103f628 Ng_0103f628::do_get(Ii_0103f628 f, Ii_0103f628 l, Ios& io, int& st, bool& v) const {
  int an = -1;
  if (io.flags() & 0x4000) {
    const Pf_0103f628& p = uf_0103f628(io.getloc());
    Bs<E> s(1, 0); s += p.fn(); s += (E)0; s += p.tn();
    an = gl_0103f628(f, l, 2, s.cstr());
  } else {
    char ac[32]; char* ep; int er = 0;
    unsigned long x = stou_0103f628(ac, &ep, gi(ac, f, l, io.flags(), io.getloc()), &er);
    if (ep != ac && er == 0 && x <= 1) an = x;
  }
  if (f.eq(l)) st |= 1;
  if (an < 0) st |= 2; else v = an != 0;
  return f;
}
// as ._ZNK11Ng_0103f6286do_getE11Ii_0103f628S0_R3IosRiRb 0103f628
