#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_FILLG 3
#define XS_DTJ
#define XS_TDW 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_0103d110 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0103d110 { mutable Sb_0103d110* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  __attribute__((always_inline)) E peek() const { Ii_0103d110* t = (Ii_0103d110*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_0103d110& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_0103d110& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0103d110& r) const { return !eqx(r); }
  Ii_0103d110& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
struct Pf_0103d110 : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_0103d110& uf_0103d110(const Lo& l) __asm__("fn_01039114");
extern "C" const void* mchr_0103d110(const char* p, int c, u32 n) throw() __asm__("fn_00b90d7c");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { void* a; void* b; };
extern "C" int m2w_0103d110(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int w2m_0103d110(char* c, u16 w, Mb* st, u32 a, u32 b) __asm__("fn_00b97bdc");
static inline u16 mk(char c, const Cv& cv) { u16 w = 0; Mb s; m2w_0103d110(&w, &c, 1, &s, cv.a); return w; }
static inline char mb(u16 w, const Cv& cv) { char c = 0; Mb s; w2m_0103d110(&c, w, &s, (u32)cv.a, (u32)cv.b); return c; }
struct Ng_0103d110 { void* v; u32 r; Cv cv; int getifld(char* a, Ii_0103d110& f, Ii_0103d110& l, u32 fl, const Lo& lo) const; };
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P8_ P8_ P8_ P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ }
int Ng_0103d110::getifld(char* a, Ii_0103d110& f, Ii_0103d110& l, u32 fl, const Lo& lo) const {
  const Pf_0103d110& pf = uf_0103d110(lo);
  const Bs<char> g = pf.gr();
  const E ks = pf.ts();
  const E e0 = mk('0', cv);
  pad_(fl);
  char* p = a;
  if (f.eq(l)) ;
  else if (({ E a_, b_; a_ = *f; b_ = mk('+', cv); a_ == b_; })) *p++ = '+', ++f;
  else if (({ E a_, b_; a_ = *f; b_ = mk('-', cv); a_ == b_; })) *p++ = '-', ++f;
  fl &= 0xe00;
  int base = fl == 0x400 ? 8 : fl == 0x800 ? 16 : fl == 0 ? 0 : 10;
  bool sd = false;
  bool nz = false;
  if (!f.eqx(l) && e0 == *f) {
    sd = true, ++f;
    if (!f.eqx(l) && (({ E a_, b_; a_ = *f; b_ = mk('x', cv); a_ == b_; }) || ({ E a_, b_; a_ = *f; b_ = mk('X', cv); a_ == b_; })) && (base == 0 || base == 16)) base = 16, sd = false, ++f;
    else if (base == 0) base = 8;
  }
  int dl = base == 0 || base == 10 ? 10 : base == 8 ? 8 : 22;
  Bs<char> gs((u32)1, (char)sd);
  u32 gi = 0;
  for (char* const e = &a[31]; !f.eqx(l); ++f)
    if (mchr_0103d110("0123456789abcdefABCDEF", *p = mb(*f, cv), dl) != 0) {
      if ((nz || *p != '0') && p < e) ++p, nz = true;
      sd = true;
      if (gs.at(gi) != 127) ++gs.at(gi);
    } else if (gs.at(gi) == '\0' || ks == (E)0 || *f != ks) break;
    else { gs.appendi((u32)1, '\0'); ++gi; }
  if (gi == 0) ;
  else if ('\0' < gs.at(gi)) ++gi;
  else sd = false;
  for (const char* q = g.cstr(); sd && 0 < gi; )
    if (*q == 127) break;
    else if ((0 < --gi && *q != gs.at(gi)) || (0 == gi && *q < gs.at(gi))) sd = false;
    else if ('\0' < q[1]) ++q;
  if (sd && !nz) *p++ = '0';
  else if (!sd) p = a;
  *p = '\0';
  return base;
}
// as ._ZNK11Ng_0103d1107getifldEPcR11Ii_0103d110S2_jRK2Lo 0103d110
