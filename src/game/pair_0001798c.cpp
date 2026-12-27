#include "wkc2.h"

extern "C" void fn_0001798c(char* d, int n, const char* s) { if (!d || !s) return; while (*s && n > 1) { *d++ = *s++; n--; } *d = 0; }
