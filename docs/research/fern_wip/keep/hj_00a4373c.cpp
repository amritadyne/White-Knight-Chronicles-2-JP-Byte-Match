#include "wkc2.h"
char* f(char* d, const char* s, u32 n) { char* r = d; if (n) { n++; do { char c = *s++; *d++ = c; if (!c) break; } while (--n); } return r; }
// as ._Z1fPcPKcj 00a4373c
