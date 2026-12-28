#include "wkc2.h"
u32 f(const char* s, u32 m) { const char* p = s; u32 n = 0; if (s) { u32 a = m, b = (u32)s; const char* e = (const char*)(a + b); while (s < e && *s) s++; n = s - p; } return n; }
// as ._Z1fPKcj 00a43938
