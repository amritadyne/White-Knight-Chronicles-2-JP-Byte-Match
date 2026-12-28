#include "wkc2.h"
extern "C" { short g_005e8b9c_0[32]; } extern "C" { int fn_005e8b9c(void* s, int k) { const short* p = g_005e8b9c_0; int i = 0; for (short c = 0; c >= 0; c = *++p, i++) if (c == (int)k) return (u8)i; return 0; } }
