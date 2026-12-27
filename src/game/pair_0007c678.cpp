#include "wkc2.h"
#include "wkc2.h"
static inline bool ld(const char* p) { u8 c = *p; return (c >= 0x81 && c <= 0x9f) || (c >= 0xe0 && c <= 0xfc); }
static inline int low(char c) { return c >= 65 && c <= 90 ? c + 32 : c; }
extern "C" void fn_0007c678(const char* s, u32* w, u32* h) { u32 n = 0; *w = 0; *h = 0; while (*s) { if (ld(s) && s[1]) { s += 2; continue; } if (*s == 10) { if (*w < n) *w = n; ++*h; n = 0; } else n++; s++; } }
