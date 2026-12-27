#include "wkc2.h"

extern "C" const char* fn_0007cb74(const char* s, char k) { if (!s || !k) return 0; const char* r = 0; const char* p = s; for (;;) { signed char c = *p; if (c == 0) return r; if (((u8)((u8)c + 127) <= 30 || (u8)((u8)c + 32) <= 28)) { if (p[1]) { p += 2; continue; } } if (!(c != k)) r = p; p++; } }
