#include "wkc2.h"
#include "wkc2_xstring.h"
typedef u16 E;
extern "C" u32 stf_01032ea0(char* b, u32 n, const char* f, const void* t, const void* nm) __asm__("fn_00bc0764");
extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01032ea0(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
struct Sb_01032ea0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_01032ea0 { bool f; Sb_01032ea0* b; Oi_01032ea0& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_01032ea0& operator*() { return *this; } Oi_01032ea0& operator++() { return *this; } Oi_01032ea0& operator++(int) { return *this; } };
struct Tp_01032ea0 { void* v; u32 r; int tn[21]; void* cv; Oi_01032ea0 do_put(Oi_01032ea0 d, void* io, E fill, const void* t, char sp, char mod) const; };
Oi_01032ea0 Tp_01032ea0::do_put(Oi_01032ea0 d, void* io, E fill, const void* t, char sp, char mod) const {
  char f[] = "!%x\0";
  u32 c; Bs<char> s;
  if (mod == 0) f[2] = sp; else { f[2] = mod; f[3] = sp; }
  for (u32 n = 16; ; n *= 2) { s.appendi(n, char()); if (0 < (c = stf_01032ea0(s.my(), s.size(), f, t, &tn))) break; }
  Mb st; const char* p; --c; p = s.my(); ++p; while (0 < c) { long m; long n; E w; switch (n = m2w_01032ea0(&w, p, c, &st, cv)) { case -2: case -1: return d; case 0: m = n; if (w == 0) n = m = sl_(p) + 1; goto o_; default: m = n; o_: *d++ = w; } c -= m; p += n; } return d;
}
// as ._ZNK11Tp_01032ea06do_putE11Oi_01032ea0PvtPKvcc 01032ea0
