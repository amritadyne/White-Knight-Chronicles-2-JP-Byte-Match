#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2 2
#define XS_CPYT
#define XS_EQ
#define XS_INS
#define XS_FILLG 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } Fb* dec() { Lk l(0); if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; } };
struct Lm : Fb { char pad[64]; };
struct Lo { Lm* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() { if (p != 0) delete p->dec(); } };
enum Fm { fm0, fmx = 0xffff }; struct Ios { char p[16]; Fm fl; int pr; int wd; char p2[8]; Lo* pl; Fm flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_0104f854 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return (unsigned char)c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct It { const E* p; It(const E* q) : p(q) {} const E& operator*() const { return *p; } It& operator++() { ++p; return *this; } It operator+(int n) const { It t(*this); t += n; return t; } It& operator+=(int n) { p += n; return *this; } It operator-(int n) const { It t(*this); t += -n; return t; } };
struct Oi_0104f854 { bool f; Sb_0104f854* b; Oi_0104f854& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_0104f854& operator*() { return *this; } Oi_0104f854& operator++() { return *this; } Oi_0104f854& operator++(int) { return *this; } };
Bs<E>& asn_(Bs<E>* t, const Bs<E>& s, u32 o, u32 n) __asm__("fn_00bce330");
static inline Bs<E>& as1(Bs<E>& t, const Bs<E>& s) { return asn_(&t, s, 0, (u32)-1); }
struct Pt { char f[4]; };
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() __asm__("fn_0102b618"); };
struct Mb_0104f854 : Fb { Mb_0104f854(u32 r) : Fb(r) {} virtual ~Mb_0104f854() {}
  virtual E ddp() const; virtual E dts() const; virtual Bs<char> dgr() const; virtual Bs<E> dcs() const; virtual Bs<E> dps() const; virtual Bs<E> dns() const; virtual int dfd() const; virtual Pt dpf() const; virtual Pt dnf() const;
  E dp() const { return ddp(); } E ts() const { return dts(); } Bs<char> gr() const { return dgr(); } Bs<E> cs() const { return dcs(); } Bs<E> ps() const { return dps(); } Bs<E> ns() const { return dns(); } int fd() const { return dfd(); } Pt pf() const { return dpf(); } Pt nf() const { return dnf(); } };
struct Mp_0104f854 : Mb_0104f854 { int x[8]; char m_40; int y[2]; void in(const Li& l) __asm__("fn_0104a720"); Mp_0104f854(u32 r, bool i) : Mb_0104f854(r), m_40(i) { in(Li("C")); } virtual ~Mp_0104f854() {} };
struct Fc_0104f854 : Mp_0104f854 { Fc_0104f854(u32 r = 0) : Mp_0104f854(r, false) {} virtual ~Fc_0104f854() {} static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_0104f854; return 4; } };
extern Id id_0104f854; extern const Fb* ps_0104f854;
extern "C" const Mb_0104f854& uf1_0104f854(const Lo& c) __asm__("fn_0104f618");
static inline const Mp_0104f854& uf0_0104f854(const Lo& c) {
  Lk l(0); const Fb* ps = ps_0104f854; const u32 i = id_0104f854; const Fb* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (Fc_0104f854::cat(&ps) == (u32)-1) ; else { pf = ps; ps_0104f854 = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }
  return *(const Mp_0104f854*)pf;
}
static inline It ene(Bs<E>& b) { return It(b.my() + b.m_n); }
static inline It enc(Bs<E>& b) { return It(b.my() + b.size()); }
static inline It beg(Bs<E>& b) { return It(b.my()); }
struct Mw_0104f854 { void* v; u32 r; void* cv;
  static Oi_0104f854 rep(Oi_0104f854 d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  static Oi_0104f854 put(Oi_0104f854 d, It p, u32 n) { for (; 0 < n; --n, ++d, ++p) *d = *p; return d; }
  Oi_0104f854 putm(Oi_0104f854 d, bool i, Ios& io, E fill, bool neg, Bs<E> v) const; };
Oi_0104f854 Mw_0104f854::putm(Oi_0104f854 d, bool i, Ios& io, E fill, bool neg, Bs<E> v) const {
  const Mb_0104f854* p;
  if (i) p = &uf1_0104f854(io.getloc()); else p = &uf0_0104f854(io.getloc());
  const E e0 = '0';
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
  if (neg) { pt = p->nf(); as1(sg, p->ns()); } else { pt = p->pf(); as1(sg, p->ps()); }
  Bs<E> sy;
  if (io.flags() & 8) sy = p->cs();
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
    case '$': d = put(d, beg(sy), sy.size()); break;
    case '+': if (0 < sg.size()) d = put(d, beg(sg), 1); break;
    case 'v':
      if (fd == 0) d = put(d, beg(v), v.size());
      else if (v.size() <= fd) { *d++ = e0; *d++ = p->dp(); d = rep(d, e0, fd - v.size()); d = put(d, beg(v), v.size()); }
      else { d = put(d, beg(v), v.size() - fd); *d++ = p->dp(); d = put(d, ene(v) - fd, fd); }
      break;
    case ' ': d = rep(d, fill, 1);
    case 'x': if (a == 0x100) { d = rep(d, fill, n); n = 0; }
  }
  if (1 < sg.size()) d = put(d, beg(sg) + 1, sg.size() - 1);
  io.width(0);
  return rep(d, fill, n);
}
// as ._ZNK11Mw_0104f8544putmE11Oi_0104f854bR3Ioscb7stub_BsIcE 0104f854
