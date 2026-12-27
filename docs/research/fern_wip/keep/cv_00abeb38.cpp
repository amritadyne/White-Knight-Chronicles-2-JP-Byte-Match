#include "wkc2.h"
extern const u8 g_011bdf50_[]; 
static inline int g(const char*const* a, const char*const* b) { const char* x = *a; const char* y = *b; int i = 0; char p, q; do { p = g_011bdf50_[(u8)x[i]]; q = g_011bdf50_[(u8)y[i]]; i++; } while (p && q && p == q); if (p == 0) return -(q != 0); if (q == 0) return 1; return p - q; }
u64 f(const char*const* a, const char*const* b) { return g(a, b); }
// as ._Z1fPKPKcS2_ 00abeb38
