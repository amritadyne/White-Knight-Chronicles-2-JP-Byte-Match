#include "wkc2.h"
static inline void sw(u8* p, int a, int b) { u8 t = p[a]; p[a] = p[b]; p[b] = t; }
extern "C" void fn_005da7c4(u8* s) { sw(s, 8, 9); sw(s, 10, 11); u8 a = s[12], b = s[13]; s[12] = s[15]; s[13] = s[14]; s[14] = b; s[15] = a; a = s[16]; b = s[17]; s[16] = s[19]; s[17] = s[18]; s[18] = b; s[19] = a; }
