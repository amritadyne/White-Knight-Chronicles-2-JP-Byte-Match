#include "wkc2.h"

extern "C" int fn_0007c8f4(const char* a, const char* b) { if (!a || !b) return 0; for (; *b; a++, b++) if (*a != *b) return 0; return 1; }
