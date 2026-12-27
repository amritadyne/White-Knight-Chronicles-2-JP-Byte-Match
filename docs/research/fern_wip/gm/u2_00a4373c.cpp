#include "wkc2.h"
char* f(char* d, const char* s, u32 n) { char* r = d; if (n) { u32 i = 0; do { char c = *s++; *d++ = c; if (!c) break; } while (i++ < n); } return r; }
// as ._Z1fPcPKcj 00a4373c
