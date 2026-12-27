#include "wkc2.h"

extern "C" const char* fn_00085f00(const char* s, const char* set) { for (; *s; s++) { char c = *s; for (const char* p = set; *p; p++) if (c == *p) goto next; return s; next:; } return s; }
