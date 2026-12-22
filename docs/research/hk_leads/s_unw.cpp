// for: 1027d04
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
// as ._ZN11Sb_@A4peekEv @A
struct Sb_@A { virtual void v0(); virtual void v1(); virtual void v2(); virtual int v3(); virtual int overflow(int c); virtual int pbackfail(int c); virtual void v6(); virtual int underflow(); virtual int uflow(); char p[28]; u16** m_32; u16** m_36; char q[8]; u16** m_48; u16** m_52; char q2[24]; long long* m_80; long long* m_84;
  u16* gp() const { return *m_32; } u16* pp() const { return *m_36; } u16* eg() const { return *m_48; } u16* ep() const { return *m_52; }
  void gbump(int n) { @{*m_80 += n; *m_84 += n; *m_32 += n;@|*m_32 += n; *m_80 += n; *m_84 += n;@|*m_80 += n; *m_32 += n; *m_84 += n;@|*m_84 += n; *m_80 += n; *m_32 += n;@|*m_32 += n; *m_84 += n; *m_80 += n;@} } void pbump(int n) { *m_36 += n; }
  int gav() const { return @{gp() ? *m_48 - gp() : 0@|gp() ? (int)(*m_48 - gp()) : 0@|*m_32 ? (int)(*m_48 - *m_32) : 0@|*m_32 ? *m_48 - *m_32 : 0@|gp() == 0 ? 0 : *m_48 - gp()@}; } int pav() const { return @{pp() ? *m_52 - pp() : 0@|pp() ? (int)(*m_52 - pp()) : 0@|*m_36 ? (int)(*m_52 - *m_36) : 0@|*m_36 ? *m_52 - *m_36 : 0@|pp() == 0 ? 0 : *m_52 - pp()@}; } int peek(); int sputn(const u16* s, int n); int sgetn(u16* s, int n); };
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
@{@|inline int pk(Sb_@A* t) { return t->uflow(); }@}
int Sb_@A::peek() { @{int c; if (gp() != 0 && gp() < eg()) return *gp(); else if (eq(eof(), c = uflow())) return c; else { pbackfail(c); return c; }@|Sb_@A* volatile_ = this; int c; if (volatile_->gp() != 0 && volatile_->gp() < eg()) return *gp(); else if (eq(eof(), c = uflow())) return c; else { pbackfail(c); return c; }@|int c; const u16* g = gp(); if (g != 0 && g < eg()) return *g; else if (eq(eof(), c = uflow())) return c; else { pbackfail(c); return c; }@|int c; if (gp() != 0 && gp() < eg()) return *gp(); c = uflow(); if (c == -1) return c; pbackfail(c); return c;@} }
