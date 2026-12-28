#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2 2
#define XS_WMT
#define XS_AI __attribute__((always_inline))
#define XS_CPYT
#define XS_EQ
#define XS_INS
#define XS_FILLG 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
static inline __attribute__((always_inline)) void dn_(u32 x) { x = x * 3 + (x >> 1); }
typedef u16 E;
template <> inline Bs<char>::~Bs() { tidy(true, 0); }

void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } Fb* dec() { Lk l(0); if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
enum Fm { fm0, fmx = 0xffff }; struct Ios { char p[16]; Fm fl; int pr; int wd; char p2[8]; Lo* pl; Fm flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_01037b64 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct It { const E* p; It(const E* q) : p(q) {} const E& operator*() const { return *p; } It& operator++() { ++p; return *this; } It operator+(int n) const { It t(*this); t += n; return t; } It& operator+=(int n) { p += n; return *this; } It operator-(int n) const { It t(*this); t += -n; return t; } };
struct Oi_01037b64 { bool f; Sb_01037b64* b; Oi_01037b64& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_01037b64& asc(E c) __asm__("fn_0102b2fc"); Oi_01037b64& operator*() { return *this; } Oi_01037b64& operator++() { return *this; } Oi_01037b64& operator++(int) { return *this; } };
Bs<E>& asn_(Bs<E>* t, const Bs<E>& s, u32 o, u32 n) __asm__("fn_0102d400");
static inline Bs<E>& as1(Bs<E>& t, const Bs<E>& s) { return asn_(&t, s, 0, (u32)-1); }
struct Pt { char f[4]; };
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() __asm__("fn_0102b618"); };
struct Mb_01037b64 : Fb { Mb_01037b64(u32 r) : Fb(r) {} virtual ~Mb_01037b64() {}
  virtual E ddp() const; virtual E dts() const; virtual Bs<char> dgr() const; virtual Bs<E> dcs() const; virtual Bs<E> dps() const; virtual Bs<E> dns() const; virtual int dfd() const; virtual Pt dpf() const; virtual Pt dnf() const;
  E dp() const { return ddp(); } E ts() const { return dts(); } Bs<char> gr() const { return dgr(); } Bs<E> cs() const { return dcs(); } Bs<E> ps() const { return dps(); } Bs<E> ns() const { return dns(); } int fd() const { return dfd(); } Pt pf() const { return dpf(); } Pt nf() const { return dnf(); } };
struct Mp_01037b64 : Mb_01037b64 { int x[8]; char m_40; int y[2]; void in(const Li& l) __asm__("fn_01031c64"); Mp_01037b64(u32 r, bool i) : Mb_01037b64(r), m_40(i) { in(Li("C")); } virtual ~Mp_01037b64() {} };
struct Fc_01037b64 : Mp_01037b64 { Fc_01037b64(u32 r = 0) : Mp_01037b64(r, true) {} virtual ~Fc_01037b64() {} static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_01037b64; return 4; } };
extern Id id_01037b64; extern const Fb* ps_01037b64;
extern "C" const Mb_01037b64& uf1_01037b64(const Lo& c) __asm__("fn_0103491c");
static inline const Mp_01037b64& uf0_01037b64(const Lo& c) {
  Lk l(0); const Fb* ps = ps_01037b64; const u32 i = id_01037b64; const Fb* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (Fc_01037b64::cat(&ps) == (u32)-1) ; else { pf = ps; ps_01037b64 = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }
  return *(const Mp_01037b64*)pf;
}
static inline It ene(Bs<E>& b) { return It(b.my() + b.m_n); }
static inline It enc(Bs<E>& b) { return It(b.my() + b.size()); }
static inline It beg(Bs<E>& b) { return It(b.my()); }
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01037b64(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_01037b64(&w, &c, 1, &s, cv); return w; }
struct Mw_01037b64 { void* v; u32 r; void* cv;
  static Oi_01037b64 rep(Oi_01037b64 d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  static Oi_01037b64 put(Oi_01037b64 d, It p, u32 n) { for (; 0 < n; --n, ++d, ++p) *d = *p; return d; }
  static Oi_01037b64 puc(Oi_01037b64 d, It p, u32 n) { for (; 0 < n; --n, ++d, ++p) (*d).asc(*p); return d; }
  Oi_01037b64 putm(Oi_01037b64 d, bool i, Ios& io, E fill, bool neg, Bs<E> v) const; };
Oi_01037b64 Mw_01037b64::putm(Oi_01037b64 d, bool i, Ios& io, E fill, bool neg, Bs<E> v) const {
  const Mb_01037b64* p;
  if (i) p = &uf0_01037b64(io.getloc()); else p = &uf1_01037b64(io.getloc());
  const E e0 = mk('0', cv);
  u32 fd = p->fd();
  Bs<char> g = p->gr();
  if (v.size() <= fd) v.insert(0, fd - v.size() + 1, e0);
  else if (*g.cstr() != 127 && '\0' < *g.cstr()) {
    const E ks = p->ts();
    const char* q = g.cstr();
    u32 o = v.size() - fd;
    while (*q != 127 && '\0' < *q && (u32)*q < o) {
      v.insert(o -= *q, 1, ks);
      if ('\0' < q[1]) ++q;
    }
  }
  Pt pt; Bs<E> sg;
  if (neg) { pt = p->nf(); sg.assigni(p->ns(), 0, (u32)-1); } else { pt = p->pf(); as1(sg, p->ps()); }
  Bs<E> sy;
  if (io.flags() & 8) as1(sy, p->cs());
  const u32 sl = sg.size();
  bool adj = false; u32 n = 0; u32 k;
  for (k = 0; k < 4; ++k) switch (pt.f[k]) {
    case '$': n += sy.size(); break;
    case '+': n += sl; break;
    case 'v': n += v.size() + (0 < fd ? 1 : 0) + (v.size() <= fd ? fd - v.size() + 1 : 0); break;
    case ' ': ++n;
    case 'x': if (k != 3) adj = true;
  }
  n = io.width() <= 0 || ({ const u32& a_ = n; (u32)io.width() <= a_; }) ? 0 : (u32)io.width() - n;
  u32 a = io.flags() & 0x1c0;
  if (a != 0x40 && (a != 0x100 || !adj)) { d = rep(d, fill, n); n = 0; }
  for (k = 0; k < 4; ++k) switch (pt.f[k]) {
    case '$': d = puc(d, beg(sy), sy.size()); break;
    case '+': if (0 < sg.size()) d = put(d, beg(sg), 1); dn_(fd); break;
    case 'v':
      if (fd == 0) d = puc(d, beg(v), v.size());
      else if (v.size() <= fd) { *d++ = e0; *d++ = p->dp(); d = rep(d, e0, fd - v.size()); d = put(d, beg(v), v.size()); }
      else { d = puc(d, beg(v), v.size() - fd); *d++ = p->dp(); d = puc(d, ({ It t_ = ene(v); int m_ = -(int)fd; It u_(t_.p + m_); u_; }), fd); }
      break;
    case ' ': d = rep(d, fill, 1);
    case 'x': if (a == 0x100) { d = rep(d, fill, n); n = 0; }
  }
  if (1 < sg.size()) d = put(d, beg(sg) + 1, sg.size() - 1);
  io.width(0);
  return rep(d, fill, n);
}
// as ._ZNK11Mw_01037b644putmE11Oi_01037b64bR3Iostb7stub_BsItE 01037b64
