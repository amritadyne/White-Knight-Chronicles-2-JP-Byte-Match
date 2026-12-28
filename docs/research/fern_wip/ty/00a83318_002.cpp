// flags: -O2
#include "wkc2.h"
static inline s64 ga(const u32& a, u16& b, u16 c) { return (b << 16) | ((s64)c << 32) | a; }
static inline void st(u16& a, u16& b, u16& c, const s64& m) { a = m; b = m >> 16; c = m >> 32; }
static inline int bt(const u16 a, u16& b, u16 c, const int& i) { return (ga(a, b, c) >> i) & 1; }
static inline void orr(u16& a, u16& b, u16& c, s64& q) { st(a, b, c, ga(a, b, c) | q); }
struct K6 { const u8 a, b, c, d, e, f; };
void f(s16* a, const int i, const int v) { u16* k = (u16*)a; if ((u32)(i - 38) <= 23) { a[i] = v; return; } if (!((u32)(i - 6) <= 31)) return; if (bt(k[3], k[4], k[5], i) && a[i] == v) return; a[i] = v; s64 q = (s64)1 << i; orr(k[0], k[1], k[2], q); orr(k[3], k[4], k[5], q); }
// as ._Z1fPsii 00a83318
