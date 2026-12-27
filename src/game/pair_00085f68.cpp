#include "wkc2.h"

extern "C" const char* fn_00085f68(const char* s, const char* set) { while (*s) { char c = *s; for (const char* p = set; *p; p++) if (c == *p) return s; s++; } return s; }
