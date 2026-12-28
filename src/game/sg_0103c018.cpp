#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_DTJ
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_0103c018 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_0103c018 { bool f; Sb_0103c018* b; Oi_0103c018& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_0103c018& operator*() { return *this; } Oi_0103c018& operator++() { return *this; } Oi_0103c018& operator++(int) { return *this; } };
struct Pf_0103c018 : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_0103c018& uf_0103c018(const Lo& l) __asm__("fn_01039114");
extern "C" const char* mchr_0103c018(const char* p, int c, u32 n) throw() __asm__("fn_00b90d7c");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_0103c018(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_0103c018(&w, &c, 1, &s, cv); return w; }
struct Np_0103c018 { void* v; u32 r; void* cv;
  static Oi_0103c018 rep(Oi_0103c018 d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  Oi_0103c018 putc(Oi_0103c018 d, const char* p, u32 n) const { for (; 0 < n; --n, ++d, ++p) *d = mk(*p, cv); return d; }
  Oi_0103c018 putg(Oi_0103c018 d, const char* p, u32 n, E k) const {
    for (; ; ++p, --n) {
      const char* e = mchr_0103c018(p, ',', n);
      u32 c = e != 0 ? e - p : n;
      d = putc(d, p, c);
      p += c;
      n -= c;
      if (n == 0) break;
      if (k != (E)0) d = rep(d, k, 1);
    }
    return d;
  }
  Oi_0103c018 iput(Oi_0103c018 d, Ios& io, E c, char* b, u32 n) const; };
Oi_0103c018 Np_0103c018::iput(Oi_0103c018 d, Ios& io, E c, char* b, u32 n) const {
  const Pf_0103c018& p = uf_0103c018(io.getloc());
  Bs<char> g = p.gr();
  u32 x = *b == '+' || *b == '-' ? 1 : *b == '0' && (b[1] == 'x' || b[1] == 'X') ? 2 : 0;
  if (*g.cstr() != 127 && '\0' < *g.cstr()) {
    const char* q = g.cstr();
    u32 o = n;
    while (*q != 127 && '\0' < *q && (u32)*q < o - x) {
      o -= *q;
      fn_00b9148c(&b[o + 1], &b[o], n + 1 - o);
      b[o] = ',';
      ++n;
      if ('\0' < q[1]) ++q;
    }
  }
  u32 z;
  z = io.width() <= 0 || (u32)io.width() <= n ? 0 : (u32)io.width() - n;
  u32 a = io.flags() & 0x1c0;
  if (a != 0x40 && a != 0x100) { d = rep(d, c, z); z = 0; }
  else if (a == 0x100) { d = putc(d, b, x); b += x; n -= x; d = rep(d, c, z); z = 0; }
  d = putg(d, b, n, p.ts());
  io.width(0);
  return rep(d, c, z);
}
// as ._ZNK11Np_0103c0184iputE11Oi_0103c018R3IostPcj 0103c018
