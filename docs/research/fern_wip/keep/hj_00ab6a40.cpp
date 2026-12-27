#include "wkc2.h"
extern const unsigned short* g_01435078_[]; extern "C" int fn_00bcb570(const char*, char**, int);
u32 f(const char* s) { const u8* q = (const u8*)s; if (q[0] == 48 && q[1] == 120) {u32 v = 0; for (char c = *s; c; c = *++s) { int k = g_01435078_[0][c]; if (k & 1) { if (k & 32) v = v * 16 + c - 48; else v = v * 16 + (k & 16 ? c - 32 : c) - 55; } } return v; } return fn_00bcb570(s, 0, 10); }
// as ._Z1fPKc 00ab6a40
