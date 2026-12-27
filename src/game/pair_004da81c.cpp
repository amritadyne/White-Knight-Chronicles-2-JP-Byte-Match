#include "wkc2.h"

extern "C" u32 fn_004da81c(int k, const u16* p, u32 i) { u32 n; switch (k) { case 1: n = 0; break; case 2: n = 4; break; case 3: n = 2; break; default: return 0; } u16 r = 0; if (n < i) return 0; r = p[i]; return r;}
