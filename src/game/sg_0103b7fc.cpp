#include "wkc2.h"
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_0103b7fc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_0103b7fc { bool f; Sb_0103b7fc* b; Oi_0103b7fc& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_0103b7fc& operator*() { return *this; } Oi_0103b7fc& operator++() { return *this; } Oi_0103b7fc& operator++(int) { return *this; } };
struct Pf_0103b7fc : Fb { virtual E dp(); virtual E ts(); virtual Bs<char> gr(); virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_0103b7fc& uf_0103b7fc(const Lo& l) __asm__("fn_01039114");
struct Np_0103b7fc { virtual void w0(); virtual void w1(); virtual Oi_0103b7fc do_put(Oi_0103b7fc d, Ios& io, E c, bool v) const; virtual Oi_0103b7fc do_put(Oi_0103b7fc d, Ios& io, E c, long v) const;
  static Oi_0103b7fc rep(Oi_0103b7fc d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  static Oi_0103b7fc put(Oi_0103b7fc d, const E* p, u32 n) { for (; 0 < n; --n, ++d, ++p) *d = *p; return d; } };
Oi_0103b7fc Np_0103b7fc::do_put(Oi_0103b7fc d, Ios& io, E c, bool v) const {
  if (!(io.flags() & 0x4000)) return do_put(d, io, c, (long)v);
  const Pf_0103b7fc& p = uf_0103b7fc(io.getloc());
  Bs<E> s; if (v) s = p.tn(); else s = p.fn();
  u32 z; z = io.width() <= 0 || (u32)io.width() <= s.size() ? 0 : (u32)io.width() - s.size();
  if ((io.flags() & 0x1c0) != 0x40) { d = rep(d, c, z); z = 0; }
  d = put(d, s.cstr(), s.size());
  io.width(0);
  return rep(d, c, z);
}
// as ._ZNK11Np_0103b7fc6do_putE11Oi_0103b7fcR3Iostb 0103b7fc
