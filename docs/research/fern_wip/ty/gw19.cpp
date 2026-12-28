#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2 2
#define XS_CPYT
#define XS_EQ
#define XS_INS
#define XS_FILLG 2
#define XS_WMT
#define XS_TDW 1
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef u16 E;
template <> inline Bs<u16>::Bs() { T::tidy(this, false, 0); }
struct Gb { char al; union { char b[16]; char* p; } u; u32 m_n, m_r; const char* my() const { return 16 <= m_r ? u.p : u.b; } const char* mz() { return m_r < 16 ? u.b : u.p; } const char* cstr() const { return my(); }
  void eos(u32 n) { Bs<char>::as(((16 <= m_r) ? u.p : u.b)[m_n = n], char()); } void tidy(bool, u32) { if (16 <= m_r) fn_00bada68(u.p); m_r = 15; eos(0); } };
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } void incx() __asm__("fn_0102b5c4"); };
struct Lm : Fb { char pad[64]; };
struct Lo { Lm* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } Lo(const Lo& r, int) throw() : p(r.p) { p->incx(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
enum Fm { fm0, fmx = 0xffff }; struct Ios { char p[16]; Fm fl; int pr; int wd; char p2[8]; Lo* pl; Fm flags() const { return fl; } Lo getloc() const { return *pl; } Lo getlocx() const { return Lo(*pl, 0); } };
struct Sb_01034b60 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline E tc(int c) { return (E)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01034b60 { mutable Sb_01034b60* b; mutable bool got; mutable E val;
  E peekx() const __asm__("fn_0102b3c0");
  E peek() const { Ii_01034b60* t = (Ii_01034b60*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eqx(const Ii_01034b60& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool eq(const Ii_01034b60& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  Ii_01034b60& operator++() { inc(); return *this; } };
struct It { const E* p; It(const E* q) : p(q) {} const E& operator*() const { return *p; } It& operator++() { ++p; return *this; } bool operator==(const It& r) const { return p == r.p; } bool operator!=(const It& r) const { return !(*this == r); } };
Bs<E>& asn_(Bs<E>* t, const Bs<E>& s, u32 o, u32 n) __asm__("fn_0102d400");
static inline Bs<E>& as1(Bs<E>& t, const Bs<E>& s) { return asn_(&t, s, 0, (u32)-1); }
struct Pt { char f[4]; };
static inline bool le_(E a, E b) { return a <= b; }
static inline bool lr_(const E& a, const E& b) { return a <= b; }
extern "C" { void* fn_00b95b68(); void* fn_00b97b68(); }
struct Cv { void *a, *b; };
struct Li { char x[144]; Cv gc() const { Cv c; c.a = fn_00b95b68(); c.b = fn_00b97b68(); return c; } Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() __asm__("fn_0102b618"); };
struct Mb_01034b60 : Fb { Mb_01034b60(u32 r) : Fb(r) {} virtual ~Mb_01034b60() {}
  virtual E ddp() const; virtual E dts() const; virtual Gb dgr() const; virtual Bs<E> dcs() const; virtual Bs<E> dps() const; virtual Bs<E> dns() const; virtual int dfd() const; virtual Pt dpf() const; virtual Pt dnf() const;
  E dp() const { return ddp(); } E ts() const { return dts(); } Gb gr() const { return dgr(); } Bs<E> cs() const { return dcs(); } Bs<E> ps() const { return dps(); } Bs<E> ns() const { return dns(); } int fd() const { return dfd(); } Pt pf() const { return dpf(); } Pt nf() const { return dnf(); } };
extern "C" void* g_01435074; extern "C" void* g_014351b8; extern "C" void* g_014351bc;
struct Tv { const short *a, *b, *c; int d; }; static inline Tv gt_() { Tv t; t.a = (const short*)g_01435074; t.b = (const short*)g_014351b8; t.c = (const short*)g_014351bc; t.d = 0; return t; }
struct Cb_01034b60 : Fb { Cb_01034b60(u32 n = 0) : Fb(n) {} virtual ~Cb_01034b60() {} };
struct Ct_01034b60 : Cb_01034b60 { Tv t; Cv cv; virtual bool dis(short m, E c) const; bool is(short m, E c) const { return dis(m, c); }
  Ct_01034b60(u32 n = 0) : Cb_01034b60(n) { init(Li("C")); } virtual ~Ct_01034b60(); void init(const Li& l) { t = gt_(); cv = l.gc(); }
  static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Ct_01034b60; return 2; } };
extern Id id_01034b60; extern const Fb* ps_01034b60;
extern "C" const Mb_01034b60& uf1_01034b60(const Lo& c) __asm__("fn_010346e0");
extern "C" const Mb_01034b60& uf0_01034b60(const Lo& c) __asm__("fn_0103491c");
static inline const Ct_01034b60& ufc_01034b60(const Lo& c) {
  Lk l(0); const Fb* ps = (const Fb*)ps_01034b60; const u32 i = id_01034b60; const Fb* pf = (const Fb*)fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = (const Fb*)ps; else if (Ct_01034b60::cat(&ps) == (u32)-1) ; else { pf = (const Fb*)ps; ps_01034b60 = ps; ((Fb*)pf)->incx(); fn_00bb0aa8(pf); }
  return *(const Ct_01034b60*)pf;
}
static inline It ene(Bs<E>& b) { return It(b.my() + b.m_n); }
static inline It beg(Bs<E>& b) { return It(b.my()); }
struct Gs { Gb& s; const bool& n; Gs(Gb& a, const bool& b) : s(a), n(b) {} ~Gs() { if (n) s.tidy(true, 0); else Tr<char>::tidy((Bs<char>*)&s, true, 0); } };
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01034b60(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_01034b60(&w, &c, 1, &s, cv); return w; }
struct Mg_01034b60 { void* v; u32 r; void* cv; Bs<E> getm(Ii_01034b60& f, Ii_01034b60& l, bool i, Ios& io) const; };
Bs<E> Mg_01034b60::getm(Ii_01034b60& f, Ii_01034b60& l, bool i, Ios& io) const {
  const Mb_01034b60* p;
  if (i) p = &uf1_01034b60(io.getlocx()); else p = &uf0_01034b60(io.getloc());
  Bs<E> sg;
  Bs<E> str;
  Pt pt = p->nf();
  bool bad = false;
  u32 n = 0;
  bool neg = false;
  for (; !bad && n < 4; ++n) switch (pt.f[n]) {
    case '$': {
      Bs<E> cs = p->cs();
      if (((io.flags() & 8) == 0 && *f != *cs.my()) || (n == 3 && sg.size() <= 1 && (f.eqx(l) || *f != *cs.my()))) cs.erase();
      It s = beg(cs);
      for (; !f.eqx(l) && s != ene(cs) && *f == *s; ++s) ++f;
      if (s != ene(cs)) bad = true;
      break; }
    case '+':
      if (!f.eqx(l)) {
        if (0 < p->ps().size() && *p->ps().my() == *f) { ++f; as1(sg, p->ps()); }
        else if (0 < p->ns().size() && *p->ns().my() == *f) { ++f; as1(sg, p->ns()); neg = true; }
      }
      break;
    case 'v': {
      const int fd = p->fd();
      E e0 = mk('0', cv);
      Gb g = p->gr();
      bool nx = false; Gs gg(g, nx);
      if (127 <= (unsigned char)*g.my()) {
        for (; !f.eqx(l) && ({ const E& c_ = *f; e0 <= c_; }) && *f <= e0 + 9; ++f) str.appendi(1, *f);
      } else {
        const E ks = p->ts();
        Bs<char> gs((u32)1, '\0');
        u32 gi = 0;
        for (; !f.eqx(l); ++f)
          if (({ const E& c_ = *f; e0 <= c_; }) && *f <= e0 + 9) {
            str.appendi(1, *f);
            if (gs.at(gi) != 127) ++gs.at(gi);
          } else if (gs.at(gi) == '\0' || ks == (E)0 || *f != ks) break;
          else { gs.appendi((u32)1, '\0'); ++gi; }
        bool gb = false;
        if (gi == 0) ;
        else if ('\0' < gs.at(gi)) ++gi;
        else gb = true;
        for (const char* q = g.my(); !gb && 0 < gi; )
          if (*q == 127) break;
          else if ((0 < --gi && *q != gs.at(gi)) || (0 == gi && gs.at(gi) > *q)) gb = true;
          else if ('\0' < q[1]) ++q;
        if (gb) bad = true;
      }
      if (!bad) {
        int nf = 0;
        if (!f.eqx(l) && *f == p->dp()) {
          while (!(++f).eqx(l) && ({ const E& c_ = *f; e0 <= c_; }) && *f <= e0 + 9)
            if (nf < fd) { str.append(1, *f); ++nf; }
        }
        if (str.size() == 0) bad = true;
        else for (; nf < fd; ++nf) str.append(1, e0);
      }
      nx = true;
      break; }
    case ' ': case 'x':
      if (n != 3) {
        const Ct_01034b60& ct = ufc_01034b60(io.getlocx());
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
  else if (neg) str.insert(0, 1, mk('-', cv));
  return str;
}
// as ._ZNK11Mg_01034b604getmER11Ii_01034b60S1_bR3Ios 01034b60
