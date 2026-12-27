#include "wkc2.h"
void f(u8* d, const u8* s, int n) { for (int i = 1; *s && i < n; i++) *d++ = *s++; *d = 0; }
// as ._Z1fPhPKhi 00aa483c
