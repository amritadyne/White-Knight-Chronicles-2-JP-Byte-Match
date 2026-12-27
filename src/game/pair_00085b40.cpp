#include "wkc2.h"
extern "C" const int g_011b1bd0[]; static inline int dg(char c) { return c - 48; } 
extern "C" int fn_00085b40(const char* s) { int g; if (*s == 43) { g = 0; s++; } else if (*s == 45) { g = 1; s++; } else g = 0; int n = 0; while ((u8)(*s - 48) <= 9) { n = n * 10 + dg(*s); s++; } return n * g_011b1bd0[g]; }
