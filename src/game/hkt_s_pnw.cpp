#include "wkc2.h"
#include "wkc2_xstring.h"
struct Sb_010283e8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual int v3(); virtual int overflow(int c); virtual int pbackfail(int c); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; u16** m_32; u16** m_36; char q[8]; u16** m_48; u16** m_52; char q2[24]; long long* m_80; long long* m_84;
  u16* gp() const { return *m_32; } u16* pp() const { return *m_36; } u16* eg() const { return *m_48; } u16* ep() const { return *m_52; }
  void gbump(int n) { *m_80 += n; *m_84 += n; *m_32 += n; } void pbump(int n) { *m_36 += n; }
  int gav() const { return gp() ? *m_48 - gp() : 0; } int pav() const { return *m_36 ? (int)(*m_52 - *m_36) : 0; } int peek(); int sputn(const u16* s, int n); int sgetn(u16* s, int n); };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
int Sb_010283e8::sputn(const u16* s, int n) { int m, r; for (r = 0; 0 < n; ) if (0 < (m = pav())) { if (n < m) m = n; fn_00bbffc0(pp(), s, m); s += m; r += m; n -= m; pbump(m); } else if (eq(eof(), overflow(*s))) break; else { ++s; ++r; --n; } return r; }
