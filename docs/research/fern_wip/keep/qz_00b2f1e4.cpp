#include "wkc2.h"
struct Al { u32 z, c, e; void as() { u32 p = c; u32 r = p & 15; if (r) { r = 16 - r; if (e < p + r) __asm__ volatile ("tw 31,1,1"); else c = p + r; } } void* al(u32 n) { void* p = (void*)c; u32 q = (u32)p + ((n + 15) & ~15); if (q > e) { __asm__ volatile ("tw 31,1,1"); p = 0; } else c = q; return p; } };
void* f(Al* a, u32 n) { a->as(); return a->al(n); }
// as ._Z1fP2Alj 00b2f1e4
