#include "wkc2.h"

extern "C" int fn_0007c220(const void* a, const void* b, u32 n) { if (a == 0) return 0; if (b == 0) return 0; if (n == 0) return 0; for (u32 i = 0; i < (u32)n; i++) if (((char*)a)[i] != ((char*)b)[i]) return 0; return 1; }
