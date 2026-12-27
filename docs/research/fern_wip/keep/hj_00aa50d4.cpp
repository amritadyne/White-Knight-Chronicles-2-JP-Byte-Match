#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Hd { char z[8]; u8 m_8; s8 m_9; char z1[6]; u32 m_16, m_20; char z2[20]; u32 m_44; };
static inline int dl(int c) { if (c > 2) return 637; return 256; }
extern "C" int fn_00aa4f48(int, int, int, int, int, int);
int f(Hd* h, int n) { if (h->m_8 != 6 || n < 0) return -1; int c = h->m_9; int m = fn_00aa4f48(6, c, le(h->m_16), le(h->m_20), 0, le(h->m_44)); int d; if (c <= 2) d = 256; else d = 637; if (n + d > m) n = m - d; return n; }
// as ._Z1fP2Hdi 00aa50d4
