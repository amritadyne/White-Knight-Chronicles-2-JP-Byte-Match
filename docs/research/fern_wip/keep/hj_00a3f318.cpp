#include "wkc2.h"
void f(char* s, u32 ip) { if (!s) return; const u8* p = (const u8*)&ip; for (int i = 0; i < 4; i++) { if (i) *s++ = 46; int v = p[i]; u32 t = v; if (v > 99) { *s++ = t / 100 + 48; t %= 100; } if (v > 9) { *s++ = t / 10 + 48; t %= 10; } *s++ = t + 48; } *s = 0; }
// as ._Z1fPcj 00a3f318
