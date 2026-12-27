#include "wkc2.h"
static inline int len(const char* s) { const char* p = s; while (*p) p++; return p - s; }
extern "C" u32 fn_0007c62c(const char* s, u32 n) { if (!s) return 0; int l = len(s) + 1; return (n + l - 1) & -n; }
