#include "wkc2.h"
u32 f(const char* s) { const char* p = s; u32 n = 0; if (s) { while (*s) s++; n = s - p; } return n; }
// as ._Z1fPKc 00a43778
