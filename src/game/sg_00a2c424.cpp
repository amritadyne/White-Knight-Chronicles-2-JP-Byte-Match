#include "wkc2.h"
extern "C" { u32 fn_00a2e6f8(u32); u32 fn_00a32a04(); u32 fn_00a329c8(); }
static inline u32 g1() { return fn_00a2e6f8(fn_00a32a04()); }
static inline u32 g2() { return fn_00a2e6f8(fn_00a329c8()); }
struct Q8_00a2c424 { u32 a, b; };
extern "C" { u32 fn_00a2d648(u32, int*, u64*, u16*, u16*); u32 fn_00a33464(u64, u32); }
u32 f_00a2c424(u32 a, u32 b) { u32 e = g1(); if (e) return e; u16 x, y; int p; u64 q; u32 r = fn_00a2d648(a, &p, &q, &x, &y); if (r == 0) r = fn_00a33464(q, b); u32 k = g2(); return k ? k : r; }
// as ._Z10f_00a2c424jj 00a2c424
