#include "wkc2.h"

extern "C" int fn_000789c8(const char* s) { int n; n = 0; while (*s) { u32 c; int k = *s; c = (u8)k; if (!(c > 127 && c - 161 > 62)) s++; else s = s + 2; n = 1 + n;} return n;}
