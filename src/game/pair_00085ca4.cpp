#include "wkc2.h"
extern "C" const int g_011b1bd0[]; static inline int dg(char c) { return c - 48; } 
extern "C" int fn_00085ca4(const char* s) { int g; switch (*s) { case 43: case 48: g = 0; s++; break; case 45: g = 1; s++; break; default: g = 0; } int n = 0; while ((u8)(*s - 48) <= 7) { n = n * 8 + dg(*s); s++; } return n * g_011b1bd0[g]; }
