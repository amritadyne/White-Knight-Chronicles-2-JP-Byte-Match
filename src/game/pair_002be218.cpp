#include "wkc2.h"
extern "C" int fn_00bc3360(const char*, char**, int); 
extern "C" void fn_002be218(u32 v, u8* a, u8* b) { u8 f = (v >> 24) == 112 ? 128 : 0; char t[4]; t[0] = v >> 16; t[1] = v >> 8; t[2] = v; t[3] = 0; int n = fn_00bc3360(t, 0, 10); *a = f | ((n >> 8) & 127); *b = n; }
