#include "wkc2.h"
struct Aa_00b2f1e4 { int z; u32 cur, end; u32 al(u32 n) { u32 p = cur; u32 q = p + n; if (q > end) { __asm__ volatile ("tw 31,1,1"); return 0; } cur = q; return p; } };
static inline u32 g(Aa_00b2f1e4* a, u32 n, u32 al) { u32 m = a->cur % al; if (m) a->al(al - m); return a->al(n); }
static inline u32 up(u32 n, u32 a) { return (n + a - 1) & ~(a - 1); }
u32 f_00b2f1e4(Aa_00b2f1e4* a, u32 n) { return g(a, (n + 15) & ~15, 16); }
// as ._Z10f_00b2f1e4P11Aa_00b2f1e4j 00b2f1e4
