#include "wkc2.h"
#include "wkc2_xstring.h"
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Io { char p[16]; u32 fl; char p2[16]; Lo* pl; u32 flags() const { return fl; } Lo getloc() const { return *pl; } };
struct Sb_010471d4 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; u8** m_32; char q[12]; u8** m_48; char q2[28]; long long* m_80; long long* m_84;
  int avail() const { return *m_32 ? *m_48 - *m_32 : 0; } int sgetc() { return 0 < avail() ? **m_32 : underflow(); } };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
struct It_010471d4 { Sb_010471d4* sb; bool got; u8 val; u8 peek() { int c; if (sb == 0 || eq(eof(), c = sb->sgetc())) sb = 0; else val = c; got = true; return val; }
  bool equal(It_010471d4& r) { if (!got) peek(); if (!r.got) r.peek(); return (sb == 0 && r.sb == 0) || (sb != 0 && r.sb != 0); } };
static inline bool operator==(It_010471d4& a, It_010471d4& b) { return a.equal(b); }
int gf_010471d4(const void* t, char* ac, It_010471d4& f, It_010471d4& l, u32 fl, const Lo& loc) __asm__("fn_01045e98");
extern "C" u32 st_010471d4(const char* s, char** ep, int hx, int* er) __asm__("fn_00b966a4");
extern "C" It_010471d4 fn_010471d4(const void* t, It_010471d4 f, It_010471d4 l, Io& io, u32& st, void*& v) {
  char ac[32]; char* ep; int er = 0;
  int hx = gf_010471d4(t, ac, f, l, 2048, io.getloc());
  u32 x = st_010471d4(ac, &ep, hx, &er);
  if (f == l) st |= 1;
  if (ep == ac || er != 0) st |= 2; else v = (void*)x;
  return f;
}
