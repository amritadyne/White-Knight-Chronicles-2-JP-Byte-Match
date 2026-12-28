#include "wkc2.h"
#define XS_DTIN
#include "wkc2_xstring.h"
typedef char E;
/* dead code: only its size counts, against the limit on inlining into one function (the original has more iterator code) */
#define P1_ x = x * 3 + (x >> 1);
#define P8_ P1_ P1_ P1_ P1_ P1_ P1_ P1_ P1_
#define P64_ P8_ P8_ P8_ P8_ P8_ P8_ P8_ P8_
static inline __attribute__((always_inline)) void pad_(u32 x) { P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P64_ P8_ P8_ P8_ P1_ P1_ P1_ P1_ }

extern "C" u32 stf_0105618c(char* b, u32 n, const char* f, const void* t, const void* nm) __asm__("fn_00bc0764");
struct Sb_0105618c { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return (unsigned char)c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_0105618c { bool f; Sb_0105618c* b;  Oi_0105618c& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_0105618c& operator*() { return *this; } Oi_0105618c& operator++() { return *this; } Oi_0105618c& operator++(int) { return *this; } };
struct Tp_0105618c { void* v; u32 r; void* tn[2]; Oi_0105618c do_put(Oi_0105618c d, void* io, E fill, const void* t, char sp, char mod) const; };
Oi_0105618c Tp_0105618c::do_put(Oi_0105618c d, void* io, E fill, const void* t, char sp, char mod) const {
  char f[] = "!%x\0";
  u32 c; Bs<E> s;
  pad_(mod);
  if (mod == 0) f[2] = sp; else { f[2] = mod; f[3] = sp; }
  for (u32 n = 16; ; n *= 2) { s.appendi(n, E()); if (0 < (c = stf_0105618c(s.my(), s.size(), f, t, &tn))) break; }
  for (const E* p = s.my(); 0 < --c; ) { int x = *++p; *d++ = x; }
  return d;
}
// as ._ZNK11Tp_0105618c6do_putE11Oi_0105618cPvcPKvcc 0105618c
