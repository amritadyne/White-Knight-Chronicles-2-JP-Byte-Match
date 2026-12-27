#include "wkc2.h"
struct Vh { int z[2]; u8 m_8; u8 y; s8 m_10; char x[21]; int m_32, m_36, m_40; };
static s64 __attribute__((noinline)) stub_00aa50d4(Vh*, int) { s64 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline u32 sw(u32 v) { return (v << 24) | ((v & 0xff00) << 8) | ((v >> 8) & 0xff00) | (v >> 24); }
int f(volatile Vh* h, s64 pos, int fl) { int len = sw(((Vh*)h)->m_32); int s = 0; int e = len; if (!(fl & 16)) { s = sw(((Vh*)h)->m_36); e = sw(((Vh*)h)->m_40); } if (fl & 32) s = e = -1; if (((Vh*)h)->m_8 == 6) { len = stub_00aa50d4(((Vh*)h), len); if (s >= 0 && s < e) { s = stub_00aa50d4(((Vh*)h), s); e = stub_00aa50d4(((Vh*)h), e); } } if (s >= 0 && e >= 0 && e > s) { if (pos >= e) { int n = ((Vh*)h)->m_10; s64 l = e - s; if (n > 0 && e + l * n <= pos) pos = e + (l * (n + 1) - pos); else pos = s + (pos - s) % l; } } else if (pos > len) pos = len; return pos; }
// as ._Z1fP2Vhli 00a959b4
