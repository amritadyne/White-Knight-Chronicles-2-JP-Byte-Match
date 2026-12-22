#include "wkc2.h"
#include "wkc2_xstring.h"
struct Sb_0102b3c0 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; u16** m_32; char q[12]; u16** m_48; char q2[28]; long long* m_80; long long* m_84;
  int avail() const { return *m_32 ? *m_48 - *m_32 : 0; } u16* inc() { u16* p = (*m_32)++; ++*m_80; ++*m_84; return p; } u16* inc2() { ++*m_80; ++*m_84; return (*m_32)++; } int sgetc() { return 0 < avail() ? **m_32 : underflow(); } int sbumpc() { return 0 < avail() ? *inc() : uflow(); } };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
struct It_0102b3c0 { Sb_0102b3c0* sb; bool got; u16 val; u16 peek() { int c; if (sb == 0 || eq(eof(), c = sb->sgetc())) sb = 0; else val = c; got = true; return val; } };
extern "C" u16 fn_0102b3c0(It_0102b3c0* s) { return s->peek(); }
