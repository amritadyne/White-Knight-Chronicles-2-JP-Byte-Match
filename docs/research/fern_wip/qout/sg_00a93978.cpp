#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Ix { u32 m_0; int m_4, m_8; u32* m_12; void* m_16; }; extern "C" int fn_00bc97a0(const char*, const char*) __attribute__((pure));
extern u8 g_012043a0_[];
static inline const char* at(u32 b, u32 v) { u32 o = le(v); if (v == 0) return (char*)g_012043a0_; return (const char*)(o + b); }
void* f(Ix* x, const char* n, int* o, int* d) { u32 b = x->m_0; if (b == 0) return 0; int lo = 0; int hi = x->m_8 - 1; while (lo <= hi) { int m = ((hi - lo) >> 1) + lo; u32 v = x->m_12[m]; u32 q = le(v); const char* s; if (v == 0) s = ""; else s = (const char*)((int)q + (int)b); int c = fn_00bc97a0(s, n); if (c > 0) hi = m - 1; else { const int& z = 0; if (c < z) lo = m + 1; else { *o = m; return x->m_16; } } } int w = x->m_4; if (w >= 0 && *d < 0) *d = w; return 0; }
// as ._Z1fP2IxPKcPiS3_ 00a93978
