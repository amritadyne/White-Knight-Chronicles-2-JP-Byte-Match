#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_FILLG 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_01043160 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline char tc(int c) { return (char)c; } static inline char tcr(const int& c) { return (char)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01043160 { mutable Sb_01043160* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_01042cb4");
  E peek() const { Ii_01043160* t = (Ii_01043160*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_01043160& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_01043160& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_01043160& r) const { return !eq(r); }
  Ii_01043160& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
struct Pf_01043160 : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_01043160& uf_01043160(const Lo& l) __asm__("fn_00bce350");
struct Lcv { char p[44]; char* dp; };
extern "C" Lcv* lcv_01043160() throw() __asm__("fn_00b90cf0");
extern "C" const void* mchr_01043160(const char* p, int c, u32 n) throw() __asm__("fn_00b90d7c");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { void* a; void* b; };
extern "C" int m2w_01043160(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int w2m_01043160(char* c, u16 w, Mb* st, u32 a, u32 b) __asm__("fn_00b97bdc");
static inline u16 mk(char c, const Cv& cv) { u16 w = 0; Mb s; m2w_01043160(&w, &c, 1, &s, cv.a); return w; }
static inline char mb(u16 w, const Cv& cv) { char c = 0; Mb s; w2m_01043160(&c, w, &s, (u32)cv.a, (u32)cv.b); return c; }
struct Ng_01043160 { void* v; u32 r; Cv cv; int getffld(char* a, Ii_01043160& f, Ii_01043160& l, const Lo& lo) const; };
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
int Ng_01043160::getffld(char* a, Ii_01043160& f, Ii_01043160& l, const Lo& lo) const {
  const Pf_01043160& pf = uf_01043160(lo);
  const Bs<char> g = pf.gr();
  char* p = a;
  if (f.eq(l)) ;
  else if (*f == '+') *p++ = '+', ++f;
  else if (*f == '-') *p++ = '-', ++f;
  bool sd = false; int sg = 0; int pt = 0; bool bad = false;
  if (*g.cstr() == 127 || *g.cstr() <= '\0') {
    for (; !f.eq(l) && '0' <= *f && *f <= '9'; sd = true, ++f)
      if (36 <= sg) ++pt;
      else if (*f == '0' && sg == 0) ;
      else { *p++ = (char)((*f - '0') + '0'), ++sg; }
  } else {
    const E ks = pf.ts();
    Bs<char> gs((u32)1, '\0');
    u32 gi = 0;
    for (; !f.eq(l); ++f)
      if ('0' <= *f && *f <= '9') {
        sd = true;
        if (36 <= sg) ++pt;
        else if (*f == '0' && sg == 0) ;
        else { *p++ = (char)((*f - '0') + '0'), ++sg; }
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
  if (!f.eqx(l) && *f == pf.dp()) { *p++ = lcv_01043160()->dp[0]; ++f; }
  if (sg == 0) {
    for (; !f.eqx(l) && *f == '0'; sd = true, ++f) --pt;
    if (pt < 0) *p++ = '0', ++pt;
  }
  for (; !f.eq(l) && '0' <= *f && *f <= '9'; sd = true, ++f)
    if (sg < 36) { *p++ = (char)((*f - '0') + '0'), ++sg; }
  if (sd && !f.eqx(l) && (*f == 'e' || *f == 'E')) {
    *p++ = 'e', ++f;
    sd = false;
    if (f.eq(l)) ;
    else if (*f == '+') *p++ = '+', ++f;
    else if (*f == '-') *p++ = '-', ++f;
    for (; !f.eqx(l) && *f == '0'; ) sd = true, ++f;
    if (sd) *p++ = '0';
    sg = 0;
    for (; !f.eqx(l) && '0' <= *f && *f <= '9'; sd = true, ++f)
      if (sg < 8) { *p++ = (char)((*f - '0') + '0'), ++sg; }
  }
  if (bad || !sd) p = a;
  *p = '\0';
  return pt;
}
// as ._ZNK11Ng_010431607getffldEPcR11Ii_01043160S2_RK2Lo 01043160
