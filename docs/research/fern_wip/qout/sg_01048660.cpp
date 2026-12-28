#include "wkc2.h"
#define Bs stub_Bs
#define XS_MY2
#define XS_CPYT
#define XS_EQ
#define XS_FILLG 1
#define XS_APS
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); void operator delete(void* p) { fn_00bada68(p); } void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_01048660 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }
  static int ti(const E& c) { return (unsigned char)c; }
  E* gi() { ++*cn; ++*tl; return (*ig)++; }
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline char tc(int c) { return (char)c; } static inline char tcr(const int& c) { return (char)c; } static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_01048660 { mutable Sb_01048660* b; mutable bool got; mutable E val;
  E peek() const { Ii_01048660* t = (Ii_01048660*)this; int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return t->val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  bool eq(const Ii_01048660& r) const { if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  bool ne(const Ii_01048660& r) const { return !eq(r); }
  Ii_01048660& operator++() { inc(); return *this; } };
static inline bool eqe(const E& a, const E& b) { return a == b; }
static inline int gl(Ii_01048660& f, Ii_01048660& l, u32 nf, const E* p) {
  {
    /* dead statements: they shift the value numbering, and with it the order of compares */
    
    const E& f0 = p[0];
    for (u32 o = 0; p[o] != (E)0; ++o) if (f0 == p[o]) ++nf;
  }
  Bs<char> s(nf, 0);
  int an = -2;
{ int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; } { int k_ = p[0] + p[1]; k_++; }   for (u32 col = 1; ; ++col, ++f, an = -1) {
    bool pre = false;
    u32 o = 0, fi = 0;
    for (; fi < nf; ++fi) {
      for (; p[o] != (E)0 && p[0] != p[o]; ++o) ;
      
      if (s.at(fi) != 0) o += s.at(fi);
      else if (p[o += col] == p[0] || p[o] == (E)0) { s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi; }
      else if (f.eq(l) || p[o] != *f) s.at(fi) = (char)(col < 127 ? col : 127);
      else pre = true;
    }
    if (!pre || f.eq(l)) break;
  }
  return an;
}
extern u32 g_01552cd8;
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() { if (id == 0) { Lk l(0); if (id == 0) id = ++g_01552cd8; } return id; } };
extern Id g_0155711c; extern const Fb* g_01557124;
struct Pf_01048660 : Fb { u32 z[4]; Pf_01048660(u32 r = 0) : Fb(r) { in(Li("C")); } virtual ~Pf_01048660(); void in(const Li& l) __asm__("fn_01042f04"); static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Pf_01048660; return 4; } virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
static inline const Pf_01048660& uf_01048660(const Lo& c) {
  Lk l(0); const Fb* ps = g_01557124; u32 i = g_0155711c; const Fb* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (Pf_01048660::cat(&ps) == (u32)-1) ; else { pf = ps; g_01557124 = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }
  return *(const Pf_01048660*)pf;
}
extern "C" unsigned long stou_01048660(const char* s, char** e, int base, int* err) __asm__("fn_00b966a4");
struct Ng_01048660 { void* v; u32 r; void* cv; int gi(char* a, Ii_01048660& f, Ii_01048660& l, u32 fl, const Lo& lo) const __asm__("fn_01045e98"); Ii_01048660 do_get(Ii_01048660 f, Ii_01048660 l, Ios& io, int& st, bool& v) const; };
Ii_01048660 Ng_01048660::do_get(Ii_01048660 f, Ii_01048660 l, Ios& io, int& st, bool& v) const {
  int an = -1;
  if (io.flags() & 0x4000) {
    const Pf_01048660& p = uf_01048660(io.getloc());
    Bs<E> s(1, 0); s += p.fn(); s += (E)0; s += p.tn();
    an = gl(f, l, 2, s.cstr());
  } else {
    char ac[32]; char* ep; int er = 0;
    unsigned long x = stou_01048660(ac, &ep, gi(ac, f, l, io.flags(), io.getloc()), &er);
    if (ep != ac && er == 0 && ({ int one = 1; x <= one; })) an = x;
  }
  if (f.eq(l)) st |= 1;
  if (an < 0) st |= 2; else v = an != 0;
  return f;
}
// as ._ZNK11Ng_010486606do_getE11Ii_01048660S0_R3IosRiRb 01048660
