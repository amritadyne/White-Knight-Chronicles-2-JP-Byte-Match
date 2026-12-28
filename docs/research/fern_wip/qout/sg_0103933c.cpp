#include "wkc2.h"
#define Bs stub_Bs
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
struct Sb_0103933c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_0103933c { mutable Sb_0103933c* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  __attribute__((always_inline)) E peek() const { Ii_0103933c* t = (Ii_0103933c*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void incx() __asm__("fn_0102b48c");
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_0103933c& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_0103933c& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_0103933c& r) const { return !eqx(r); }
  Ii_0103933c& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
struct Pf_0103933c : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_0103933c& uf_0103933c(const Lo& l) __asm__("fn_01039114");
struct Lcv { char p[44]; char* dp; };
extern "C" Lcv* lcv_0103933c() throw() __asm__("fn_00b90cf0");
extern "C" const void* mchr_0103933c(const char* p, int c, u32 n) throw() __asm__("fn_00b90d7c");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { void* a; void* b; };
extern "C" int m2w_0103933c(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int w2m_0103933c(char* c, u16 w, Mb* st, u32 a, u32 b) __asm__("fn_00b97bdc");
static inline u16 mk(char c, const Cv& cv) { u16 w = 0; Mb s; m2w_0103933c(&w, &c, 1, &s, cv.a); return w; }
static inline char mb(u16 w, const Cv& cv) { char c = 0; Mb s; w2m_0103933c(&c, w, &s, (u32)cv.a, (u32)cv.b); return c; }
struct Ng_0103933c { void* v; u32 r; Cv cv; int getffld(char* a, Ii_0103933c& f, Ii_0103933c& l, const Lo& lo) const; };
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline bool le_(const E& a, const E& b) { return a <= b; }
static inline bool lt_(const E& a, const E& b) { return a < b; }
int Ng_0103933c::getffld(char* a, Ii_0103933c& f, Ii_0103933c& l, const Lo& lo) const {
  const Pf_0103933c& pf = uf_0103933c(lo);
  const Bs<char> g = pf.gr();
  const E e0 = mk('0', cv);
  char* p = a;
  if (f.eqx(l)) ;
  else if (({ E a_, b_; a_ = *f; b_ = mk('+', cv); a_ == b_; })) *p++ = '+', f.incx();
  else if (({ E a_, b_; a_ = *f; b_ = mk('-', cv); a_ == b_; })) *p++ = '-', f.incx();
  bool sd = false; int sg = 0; int pt = 0; bool bad = false;
  if (*g.cstr() == 127 || *g.cstr() <= '\0') {
    for (; !f.eqx(l) && e0 <= *f && *f <= e0 + 9; sd = true, f.incx())
      if (36 <= sg) ++pt;
      else if (*f == e0 && sg == 0) ;
      else { *p++ = (char)((*f - e0) + '0'), ++sg; }
  } else {
    const E ks = pf.ts();
    Bs<char> gs((u32)1, '\0');
    u32 gi = 0;
    for (; !f.eqx(l); f.incx())
      if (e0 <= *f && *f <= e0 + 9) {
        sd = true;
        if (36 <= sg) ++pt;
        else if (*f == e0 && sg == 0) ;
        else { *p++ = (char)((*f - e0) + '0'), ++sg; }
        if (gs.at(gi) != 127) ++gs.at(gi);
      } else if (gs.at(gi) == '\0' || ks == (E)0 || *f != ks) break;
      else { gs.appendi((u32)1, '\0'); ++gi; }
    if (gi == 0) ;
    else if ('\0' < gs.at(gi)) ++gi;
    else bad = true;
    for (const char* q = g.cstr(); !bad && 0 < gi; )
      if (*q == 127) break;
      else if ((0 < --gi && *q != gs.at(gi)) || (0 == gi && *q < gs.at(gi))) bad = true;
      else if ('\0' < q[1]) ++q;
  }
  if (sd && sg == 0) *p++ = '0';
  if (!f.eqx(l) && *f == pf.dp()) { *p++ = lcv_0103933c()->dp[0]; f.incx(); }
  if (sg == 0) {
    for (; !f.eqx(l) && *f == e0; sd = true, f.incx()) --pt;
    if (pt < 0) *p++ = '0', ++pt;
  }
  for (; !f.eqx(l) && *f >= e0 && *f <= e0 + 9; sd = true, f.incx())
    if (sg < 36) { *p++ = (char)((*f - e0) + '0'), ++sg; }
  if (sd && !f.eqx(l) && (({ E a_, b_; a_ = *f; b_ = mk('e', cv); a_ == b_; }) || ({ E a_, b_; a_ = *f; b_ = mk('E', cv); a_ == b_; }))) {
    *p++ = 'e', f.incx();
    sd = false;
    if (f.eqx(l)) ;
    else if (({ E a_, b_; a_ = *f; b_ = mk('+', cv); a_ == b_; })) *p++ = '+', f.incx();
    else if (({ E a_, b_; a_ = *f; b_ = mk('-', cv); a_ == b_; })) *p++ = '-', f.incx();
    for (; !f.eqx(l) && *f == e0; ) sd = true, f.incx();
    if (sd) *p++ = '0';
    sg = 0;
    for (; !f.eqx(l) && *f >= e0 && *f <= e0 + 9; sd = true, f.incx())
      if (sg < 8) { *p++ = (char)((*f - e0) + '0'), ++sg; }
  }
  if (bad || !sd) p = a;
  *p = '\0';
  return pt;
}
// as ._ZNK11Ng_0103933c7getffldEPcR11Ii_0103933cS2_RK2Lo 0103933c
