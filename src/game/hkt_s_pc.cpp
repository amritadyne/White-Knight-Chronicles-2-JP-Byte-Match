#include "wkc2.h"
#include "wkc2_xstring.h"
struct Sb_01042cb4 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; unsigned char** m_32; char q[12]; unsigned char** m_48; char q2[28]; long long* m_80; long long* m_84;
  int avail() const { return *m_32 ? *m_48 - *m_32 : 0; } int sgetc() { return 0 < avail() ? **(u8**)m_32 : underflow(); } };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
struct It_01042cb4 { Sb_01042cb4* sb; bool got; char val; char peek() { int c; if (sb == 0 || eq(eof(), c = sb->sgetc())) sb = 0; else val = c; got = true; return val; }
};
extern "C" char fn_01042cb4(It_01042cb4* s) { return s->peek(); }
