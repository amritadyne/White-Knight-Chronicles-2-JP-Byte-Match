#include "wkc2.h"
extern "C" int fn_00280f00(u32* o, u32 k) { *o = 0; u32 x; switch (k) { case 1: case 2: case 3: x = 0x4fd05a87; break; case 5: case 53: x = 0x805d11ee; break; case 19: case 26: x = 0x351009e7; break; case 23: case 25: x = 0xba50fc47; break; case 18: case 22: x = 0x08702057; break; case 4: x = 0xfdf08697; break; default: return 0; } *o = x; return 1; }
