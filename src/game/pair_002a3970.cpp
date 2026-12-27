#include "wkc2.h"

extern "C" int fn_002a3970(u32 x) { int n = 0; if (x & 4) n++; if (x & 8) n++; if (x & 16) n++; if (x & 32) n++; if (x & 64) n++; return n; }
