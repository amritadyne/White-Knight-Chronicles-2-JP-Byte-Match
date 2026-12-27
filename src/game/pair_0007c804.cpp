#include "wkc2.h"
#include "wkc2.h"
static inline bool sj(u8 c) { return (u8)(c - 0x81) <= 30 || (u8)(c - 0xe0) <= 28; }
static inline int lo(char c) { return c >= 65 && c <= 90 ? c + 32 : c; }
extern "C" int fn_0007c804(const char* a, const char* b) { if (!a || !b) return 0; do { if (sj(*a) && a[1]) { if (b[0] != a[0] || b[1] != a[1]) return 0; a += 2; b += 2; } else { if (lo(*a) != lo(*b)) return 0; a++; b++; } } while (*a); return 1; }
