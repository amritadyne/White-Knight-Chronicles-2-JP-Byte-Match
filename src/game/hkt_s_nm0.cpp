#include "wkc2.h"
#include "wkc2_xstring.h"
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Io { char p[16]; void* fl; char p2[16]; Lo* pl;  Lo getloc() const { return *pl; } };
struct Sb_0103f018 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; u16** m_32; char q[12]; u16** m_48; char q2[28]; long long* m_80; long long* m_84;
  int avail() const { return *m_32 ? *m_48 - *m_32 : 0; } int sgetc() { return 0 < avail() ? **m_32 : underflow(); } };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
struct It_0103f018 { Sb_0103f018* sb; bool got; u16 val; u16 peek() { int c; if (sb == 0 || eq(eof(), c = sb->sgetc())) sb = 0; else val = c; got = true; return val; }
  bool equal(It_0103f018& r) { if (!got) peek(); if (!r.got) r.peek(); return (sb == 0 && r.sb == 0) || (sb != 0 && r.sb != 0); } };
static inline bool operator==(It_0103f018& a, It_0103f018& b) { return a.equal(b); }
int gf_0103f018(const void* t, char* ac, It_0103f018& f, It_0103f018& l, void* fl, const Lo& loc) __asm__("fn_0103d110");
extern "C" u32 st_0103f018(const char* s, char** ep, int hx, int* er) __asm__("fn_00b966a4");
extern "C" It_0103f018 fn_0103f018(const void* t, It_0103f018 f, It_0103f018 l, Io& io, u32& st, u32& v) {
  char ac[32]; char* ep; int er = 0;
  int hx = gf_0103f018(t, ac, f, l, io.fl, io.getloc());
  char* p = ac[0] == '-' ? ac + 1 : ac;
  u32 x = st_0103f018(p, &ep, hx, &er);
  if (f == l) st |= 1;
  if (ep == p || er != 0) st |= 2; else { u32 r = x; if (ac[0] == '-') r = 0 - x; v = r; }
  return f;
}
