#include "wkc2.h"

extern "C" u32 fn_0007d1a4(char* d, const char* s, char to, char from) { if (!d) return 0; char* p = d; u32 n = 0; if (!s) { *d = 0; return 0; } while (*s) { if (*s == from) { *p = to; n++; } else *p = *s; s++; p++; } *p = 0; return n; }
