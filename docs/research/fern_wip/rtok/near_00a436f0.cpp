#include "wkc2.h"
char* f(char* d, const char* s, u32 n) { u32 zz0_ = n; char* r = d; if (zz0_) { zz0_++; do { char c = *s++; *d++ = c; if (!c) break; } while (--n); d[-1] = 0; } return r; }
// as ._Z1fPcPKcj 00a436f0
