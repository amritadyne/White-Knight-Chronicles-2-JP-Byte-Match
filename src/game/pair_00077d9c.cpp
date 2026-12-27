#include "wkc2.h"
#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_00077d04(char* p0, const char* p1, u32 p2) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
static inline u32 len(const char* s) { u32 n = 0; while (s[n]) n++; return n; }
extern "C" u32 fn_00077d9c(char* d, const char* s, u32 n) { if (n == 0) return n; u32 l = len(d); if (l == n - 1) return n; if (l >= n) return 0; return l + stub_00077d04(d + l, s, n - l); }
