#include "wkc2.h"
char* f_00a436f0(char* d, const char* s, u32 n) { char* r = d; if (n) { u32 i = 0; do { char c = *s++; *d++ = c; if (!c) break; } while (i++ < n); d[-1] = 0; } return r; }
// as ._Z10f_00a436f0PcPKcj 00a436f0
