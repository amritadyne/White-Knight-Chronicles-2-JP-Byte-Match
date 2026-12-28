#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2 2
#define XS_CPYT
#define XS_EQ
#define XS_INS
#define XS_FILLG 1
#define XS_DTJ
#define XS_TIDY_CALL
#define XS_AI __attribute__((always_inline))
#include "wkc2_xstring.h"
typedef u16 E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_01040308 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_01040308 { bool f; Sb_01040308* b; Oi_01040308& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_01040308& operator*() { return *this; } Oi_01040308& operator++() { return *this; } Oi_01040308& operator++(int) { return *this; } };
struct Pf_01040308 : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; E tsw() const { return ts(); } E dpw() const { return dp(); } Bs<char> grw() const { return gr(); } };
extern const Pf_01040308& uf_01040308(const Lo& l) __asm__("fn_01039114");
extern "C" const char* mchr_01040308(const char* p, int c, u32 n) throw() __asm__("fn_00b90d7c");
struct Lcv { char p[44]; char* dp; };
extern "C" Lcv* lcv_01040308() throw() __asm__("fn_00b90cf0");
extern "C" u32 cspn_01040308(const char* s, const char* t) throw() __asm__("fn_00b938e8");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01040308(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_01040308(&w, &c, 1, &s, cv); return w; }
struct Np_01040308 { void* v; u32 r; void* cv;
  static Oi_01040308 rep(Oi_01040308 d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  Oi_01040308 putc(Oi_01040308 d, const char* p, u32 n) const { for (; 0 < n; --n, ++d, ++p) *d = mk(*p, cv); return d; }
  Oi_01040308 putg(Oi_01040308 d, const char* p, u32 n, E k) const {
    for (; ; ++p, --n) {
      const char* e = mchr_01040308(p, ',', n);
      u32 c = e != 0 ? e - p : n;
      d = putc(d, p, c);
      p += c;
      n -= c;
      if (n == 0) break;
      if (k != (E)0) d = rep(d, k, 1);
    }
    return d;
  }
  Oi_01040308 fput(Oi_01040308 d, Ios& io, E c, const char* p, u32 be, u32 af, u32 tr, u32 n) const; };
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void dn_(u32 x) { P1_ }
static inline __attribute__((always_inline)) void pad_(u32 x) {P8_ P8_ P8_ P1_ P1_ P1_ P1_ P1_ P1_}
Oi_01040308 Np_01040308::fput(Oi_01040308 d, Ios& io, E c, const char* p, u32 be, u32 af, u32 tr, u32 n) const {
  const Pf_01040308& pf = uf_01040308(io.getloc());
  Bs<char> g = pf.gr();
  const E ks = pf.tsw();
  Bs<char> gs;
  const E e0 = mk('0', cv);
  pad_((u32)p);
  u32 sg = *p == '+' || *p == '-' ? 1 : 0;
  char pt[3];
  pt[0] = lcv_01040308()->dp[0]; pt[1] = 'e'; pt[2] = '\0';
  if (*g.cstr() != 127 && '\0' < *g.cstr()) {
    gs.appends(p, n);
    const char* e;
    if ((e = mchr_01040308(p, 'e', n)) == 0) gs.appendi(tr, '0'); else gs.insert(e - p, tr, '0');
    if ((e = mchr_01040308(p, pt[0], n)) == 0) gs.appendi(be, '0');
    else { gs.insert(e - p + 1, af, '0'); gs.insert(e - p, be, '0'); }
    const char* q = g.cstr();
    u32 o = cspn_01040308(gs.cstr(), pt);
    while (*q != 127 && '\0' < *q && (u32)*q < o - sg) {
      gs.insert(o -= *q, 1, ',');
      if ('\0' < q[1]) ++q;
    dn_(n);
    }
    p = &gs.at(0);
    be = 0; af = 0; tr = 0;
    n = gs.size();
  }
  u32 z;
  z = be + af + tr + n;
  z = io.width() <= 0 || ({ const u32& a_ = (u32)io.width(); a_ <= z; }) ? 0 : (u32)io.width() - z;
  u32 a = io.flags() & 0x1c0;
  if (a != 0x40 && a != 0x100) { d = rep(d, c, z); z = 0; }
  else if (a == 0x100) { if (sg) { d = putc(d, p, 1); ++p; --n; } d = rep(d, c, z); z = 0; }
  const char* r = mchr_01040308(p, pt[0], n);
  if (r != 0) {
    u32 k = r - p + 1;
    d = putg(d, p, k - 1, ks);
    d = rep(d, e0, be);
    d = rep(d, pf.dpw(), 1);
    d = rep(d, e0, af);
    p += k; n -= k;
  }
  if ((r = mchr_01040308(p, 'e', n)) != 0) {
    u32 k = r - p + 1;
    d = putg(d, p, k - 1, ks);
    d = rep(d, e0, tr); tr = 0;
    d = putc(d, io.flags() & 4 ? "E" : "e", 1);
    p += k; n -= k;
  }
  d = putg(d, p, n, ks);
  d = rep(d, e0, tr);
  io.width(0);
  return rep(d, c, z);
}
// as ._ZNK11Np_010403084fputE11Oi_01040308R3IostPKcjjjj 01040308
