#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_FILLG 1
#define XS_DTJ
#define XS_TDW 3
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); void operator delete(void* p) { fn_00bada68(p); } void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_01045e98 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline E tcr(const int& c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01045e98 { mutable Sb_01045e98* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  __attribute__((always_inline)) E peek() const { Ii_01045e98* t = (Ii_01045e98*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_01045e98& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_01045e98& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_01045e98& r) const { return !eqx(r); }
  Ii_01045e98& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
extern u32 g_01552cd8;
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() { if (id == 0) { Lk l(0); if (id == 0) id = ++g_01552cd8; } return id; } };
extern Id g_0155711c; extern const Fb* g_01557124;
struct Pf_01045e98 : Fb { u32 z[4]; Pf_01045e98(u32 r = 0) : Fb(r) { Li i("C"); in(i); } virtual ~Pf_01045e98(); void in(const Li& l) __asm__("fn_01042f04"); static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Pf_01045e98; return 4; } virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern "C" const void* mchr_01045e98(const char* p, int c, u32 n) throw() __asm__("fn_00b90d7c");
static inline const Pf_01045e98& uf_01045e98(const Lo& c) {
  Lk l(0); const Fb* ps = g_01557124; u32 i = g_0155711c; const Fb* pf = fn_00bb0b1c(&c, i);
  if (pf == 0) { if (ps == 0) { if (Pf_01045e98::cat(&ps) == (u32)-1) ; g_01557124 = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); } pf = ps; }
  return *(const Pf_01045e98*)pf;
}
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { void* a; void* b; };
static inline E mk(char c, const Cv&) { return c; }
static inline char mb(E w, const Cv&) { return w; }
struct Ng_01045e98 { void* v; u32 r; Cv cv; int getifld(char* a, Ii_01045e98& f, Ii_01045e98& l, u32 fl, const Lo& lo) const; };
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P8_ P8_ P8_ P8_ P8_ P8_ }
int Ng_01045e98::getifld(char* a, Ii_01045e98& f, Ii_01045e98& l, u32 fl, const Lo& lo) const {
  const Pf_01045e98& pf = uf_01045e98(lo);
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
  if (!f.eqx(l) && e0 == *f) {
    sd = true, ++f;
    if (!f.eqx(l) && (({ E a_, b_; a_ = *f; b_ = mk('x', cv); a_ == b_; }) || ({ E a_, b_; a_ = *f; b_ = mk('X', cv); a_ == b_; })) && (base == 0 || base == 16)) base = 16, sd = false, ++f;
    else if (base == 0) base = 8;
  }
  int dl = base == 0 || base == 10 ? 10 : base == 8 ? 8 : 22;
  Bs<char> gs((u32)1, (char)sd);
  u32 gi = 0;
  bool nz = false;
  for (char* const e = &a[31]; !f.eqx(l); ++f)
    if (mchr_01045e98("0123456789abcdefABCDEF", *p = mb(*f, cv), dl) != 0) {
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
// as ._ZNK11Ng_01045e987getifldEPcR11Ii_01045e98S2_jRK2Lo 01045e98
