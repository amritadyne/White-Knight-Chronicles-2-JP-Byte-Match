#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Hd { char z[8]; u8 m_8; signed char m_9; char y[6]; u32 m_16, m_20; char x[20]; u32 m_44; };
static int __attribute__((noinline)) stub_00aa4f48(int, int, int, int, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
int f(Hd* h, int n) { if (h->m_8 != 6 || n < 0) return -1; int c = h->m_9; int m = stub_00aa4f48(6, c, le(h->m_16), le(h->m_20), 0, le(h->m_44)); int d = c > 2 ? 637 : 256; if (n + d > m) n = m - d; return n; }
// as ._Z1fP2Hdi 00aa50d4
