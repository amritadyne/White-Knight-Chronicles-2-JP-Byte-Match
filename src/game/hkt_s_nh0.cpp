#include "wkc2.h"
#include "wkc2_xstring.h"
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Io { char p[16]; u32 fl; char p2[16]; Lo* pl; u32 flags() const { return fl; } Lo getloc() const { return *pl; } };
struct Sb_01045604 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; u8** m_32; char q[12]; u8** m_48; char q2[28]; long long* m_80; long long* m_84;
  int avail() const { return *m_32 ? *m_48 - *m_32 : 0; } int sgetc() { return 0 < avail() ? **m_32 : underflow(); } };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
struct It_01045604 { Sb_01045604* sb; bool got; u8 val; u8 peek() { int c; if (sb == 0 || eq(eof(), c = sb->sgetc())) sb = 0; else val = c; got = true; return val; }
  bool equal(It_01045604& r) { if (!got) peek(); if (!r.got) r.peek(); return (sb == 0 && r.sb == 0) || (sb != 0 && r.sb != 0); } };
static inline bool operator==(It_01045604& a, It_01045604& b) { return a.equal(b); }
int gf_01045604(const void* t, char* ac, It_01045604& f, It_01045604& l, const Lo& loc) __asm__("fn_01043160");
extern "C" double st_01045604(const char* s, char** ep, int hx, int* er) __asm__("fn_00ba5830");
extern "C" It_01045604 fn_01045604(const void* t, It_01045604 f, It_01045604 l, Io& io, u32& st, double& v) {
  char ac[56]; char* ep; int er = 0;
  double x = st_01045604(ac, &ep, gf_01045604(t, ac, f, l, io.getloc()), &er);
  if (f == l) st |= 1;
  if (ep == ac || er != 0) st |= 2; else v = x;
  return f;
}
