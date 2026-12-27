#include "wkc2.h"
static inline void sw(u8* p, int a, int b) { u8 t = p[a]; p[a] = p[b]; p[b] = t; } static inline void r2(u8* p) { u8 a = p[0]; p[0] = p[1]; p[1] = a; } static inline void r4(u8* p) { u8 a = p[0], b = p[1]; p[0] = p[3]; p[1] = p[2]; p[2] = b; p[3] = a; }
extern "C" void fn_005da854(u8* s) { sw(s, 6, 7); u8 a = s[8], b = s[9]; s[8] = s[11]; s[9] = s[10]; s[10] = b; s[11] = a; a = s[12]; b = s[13]; s[12] = s[15]; s[13] = s[14]; s[14] = b; s[15] = a; }
