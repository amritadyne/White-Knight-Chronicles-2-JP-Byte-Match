#include "wkc2.h"
typedef long long s64; typedef unsigned long long u64; extern "C" { void fn_00a92520(); void fn_00a91634(); }
static inline s64 gt(unsigned short* p) { return ((s64)p[2] << 32) | (p[1] << 16) | p[0]; } static inline void st(unsigned short* p, s64 m) { p[0] = m; p[1] = m >> 16; p[2] = m >> 32; }
struct Mk { unsigned short a, b, c; }; static inline void sm(Mk* p, u32 b) { s64 m = ((s64)p->c << 32) | (p->b << 16) | p->a; m |= 1LL << b; p->a = m; p->b = m >> 16; p->c = m >> 32; }
void f(Mk* p, int b) { if ((u32)(b - 6) <= 31) { fn_00a92520(); sm(p, b); fn_00a91634(); } }
// as ._Z1fP2Mki 00aa6dcc
