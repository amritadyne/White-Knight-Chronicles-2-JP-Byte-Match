#include "wkc2.h"
extern "C" { char* fn_00bc31f0(char*, const char*); unsigned long fn_00bc2f00(const char*); char* fn_00bc3200(char*, const char*); }
extern "C" int fn_0001e5ec(const char* a, const char* b, char* c) { if (a == 0 | c == 0) return 0; fn_00bc31f0(c, a); int n = fn_00bc2f00(c); u32 i = n; while (i) { i--; if (c[i] == '.') { c[i + 1] = 0; break; } } n = i; if (b) { fn_00bc3200(c, b); return 1; } c[n] = 0; return 1; }
