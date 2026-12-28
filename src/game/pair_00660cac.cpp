#include "wkc2.h"
extern "C" { u32 g_00660cac_0[8]; } extern "C" { int fn_00660cac(u32 k) { int i = 0; for (const u32* p = g_00660cac_0; *p; p++, i++) if (k == *p) return (u8)i; return (u8)i; } }
