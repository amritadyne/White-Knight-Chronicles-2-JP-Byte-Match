#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2 2
#define XS_CPYT
#define XS_EQ
#define XS_INS
#define XS_FILLG 2
#define XS_TDW 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lm : Fb { char pad[64]; };
struct Lo { Lm* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
enum Fm { fm0, fmx = 0xffff }; struct Ios { char p[16]; Fm fl; int pr; int wd; char p2[8]; Lo* pl; Fm flags() const { return fl; } Lo getloc() const { return *pl; } };
struct Sb_01051358 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline char tc(int c) { return (char)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01051358 { mutable Sb_01051358* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_01042cb4");
  E peek() const { Ii_01051358* t = (Ii_01051358*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_01051358& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_01051358& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  Ii_01051358& operator++() { inc(); return *this; } };
struct It { const E* p; It(const E* q) : p(q) {} const E& operator*() const { return *p; } It& operator++() { ++p; return *this; } bool operator==(const It& r) const { return p == r.p; } bool operator!=(const It& r) const { return !(*this == r); } };
Bs<E>& asn_(Bs<E>* t, const Bs<E>& s, u32 o, u32 n) __asm__("fn_00bce330");
static inline Bs<E>& as1(Bs<E>& t, const Bs<E>& s) { return asn_(&t, s, 0, (u32)-1); }
struct Pt { char f[4]; };
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() __asm__("fn_0102b618"); };
struct Mb_01051358 : Fb { Mb_01051358(u32 r) : Fb(r) {} virtual ~Mb_01051358() {}
  virtual E ddp() const; virtual E dts() const; virtual Bs<char> dgr() const; virtual Bs<E> dcs() const; virtual Bs<E> dps() const; virtual Bs<E> dns() const; virtual int dfd() const; virtual Pt dpf() const; virtual Pt dnf() const;
  E dp() const { return ddp(); } E ts() const { return dts(); } Bs<char> gr() const { return dgr(); } Bs<E> cs() const { return dcs(); } Bs<E> ps() const { return dps(); } Bs<E> ns() const { return dns(); } int fd() const { return dfd(); } Pt pf() const { return dpf(); } Pt nf() const { return dnf(); } };
extern "C" void* g_01435074; extern "C" void* g_014351b8; extern "C" void* g_014351bc;
struct Tv { const short *a, *b, *c; int d; }; static inline Tv gt_() { Tv t; t.a = (const short*)g_01435074; t.b = (const short*)g_014351b8; t.c = (const short*)g_014351bc; t.d = 0; return t; }
struct Cb_01051358 : Fb { Cb_01051358(u32 n = 0) : Fb(n) {} virtual ~Cb_01051358() {} };
struct Ct_01051358 : Cb_01051358 { Tv t; bool is(short m, char c) const { return (t.a[(unsigned char)c] & m) != 0; }
  Ct_01051358(u32 n = 0) : Cb_01051358(n) { init(Li("C")); } virtual ~Ct_01051358(); void init(const Li&) { t = gt_(); }
  static u32 cat(const Ct_01051358** p) { if (p != 0 && *p == 0) *p = new Ct_01051358; return 2; } };
extern Id id_01051358; extern const Fb* ps_01051358;
extern "C" const Mb_01051358& uf1_01051358(const Lo& c) __asm__("fn_0104f618");
extern "C" const Mb_01051358& uf0_01051358(const Lo& c) __asm__("fn_01051114");
static inline const Ct_01051358& ufc_01051358(const Lo& c) {
  Lk l(0); const Ct_01051358* ps = (const Ct_01051358*)ps_01051358; const u32 i = id_01051358; Fb* pf = (Fb*)fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = (Fb*)ps; else if (Ct_01051358::cat(&ps) == (u32)-1) ; else { ps_01051358 = ps; pf = (Fb*)ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }
  return *(const Ct_01051358*)pf;
}
static inline It ene(Bs<E>& b) { return It(b.my() + b.m_n); }
static inline It beg(Bs<E>& b) { return It(b.my()); }
struct Mg_01051358 { void* v; u32 r; void* cv; Bs<char> getm(Ii_01051358& f, Ii_01051358& l, bool i, Ios& io) const; };
Bs<char> Mg_01051358::getm(Ii_01051358& f, Ii_01051358& l, bool i, Ios& io) const {
  const Mb_01051358* p;
  if (i) p = &uf1_01051358(io.getloc()); else p = &uf0_01051358(io.getloc());
  Bs<E> sg;
  Bs<char> str;
  Pt pt = p->nf();
  bool neg = false;
  bool bad = false;
  for (u32 n = 0; !bad && n < 4; ++n) switch (pt.f[n]) {
    case '$': {
      Bs<E> cs = p->cs();
      if (((io.flags() & 8) == 0 && *f != *cs.cstr()) || (n == 3 && sg.size() <= 1 && (f.eq(l) || *f != *cs.cstr()))) cs.erase();
      It s = beg(cs);
      for (; !f.eqx(l) && s != ene(cs) && *f == *s; ++s) ++f;
      if (s != ene(cs)) bad = true;
      break; }
    case '+':
      if (!f.eq(l)) {
        if (0 < p->ps().size() && *p->ps().cstr() == *f) { ++f; sg.assigni(p->ps(), 0, (u32)-1); }
        else if (0 < p->ns().size() && *p->ns().cstr() == *f) { ++f; as1(sg, p->ns()); neg = true; }
      }
      break;
    case 'v': {
      const int fd = p->fd();
      Bs<char> g = p->gr();
      if (127 <= (unsigned char)*g.cstr()) {
        for (; !f.eqx(l) && '0' <= *f && *f <= '9'; ++f) str.append(1, *f);
      } else {
        const E ks = p->ts();
        Bs<char> gs((u32)1, '\0');
        u32 gi = 0;
        for (; !f.eq(l); ++f)
          if ('0' <= *f && *f <= '9') {
            str.append(1, *f);
            if (gs.at(gi) != 127) ++gs.at(gi);
          } else if (gs.at(gi) == '\0' || ks == (E)0 || *f != ks) break;
          else { gs.appendi((u32)1, '\0'); ++gi; }
        bool gb = false;
        if (gi == 0) ;
        else if ('\0' < gs.at(gi)) ++gi;
        else gb = true;
        for (const char* q = g.cstr(); !gb && 0 < gi; )
          if (*q == 127) break;
          else if ((0 < --gi && *q != gs.at(gi)) || (0 == gi && *q < gs.at(gi))) gb = true;
          else if ('\0' < q[1]) ++q;
        if (gb) bad = true;
      }
      if (!bad) {
        int nf = 0;
        if (!f.eqx(l) && *f == p->dp()) {
          while (!(++f).eqx(l) && '0' <= *f && *f <= '9')
            if (nf < fd) { str.append(1, *f); ++nf; }
        }
        if (str.size() == 0) bad = true;
        else for (; nf < fd; ++nf) str.append(1, '0');
      }
      break; }
    case ' ': case 'x':
      if (n != 3) {
        const Ct_01051358& ct = ufc_01051358(io.getloc());
        for (; !f.eqx(l) && ct.is(324, *f); ++f) ;
      }
      break;
  }
  if (!bad && 1 < sg.size()) {
    It s = beg(sg);
    for (; !f.eqx(l) && ++s != ene(sg) && *f == *s; ++f) ;
    if (s != ene(sg)) bad = true;
  }
  if (bad) str.erase();
  else if (neg) str.insert(0, 1, '-');
  return str;
}
// as ._ZNK11Mg_010513584getmER11Ii_01051358S1_bR3Ios 01051358
