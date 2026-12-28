#include "wkc2.h"
extern "C" { char* fn_0007ca44(char* s, char c) { if (!s || !c) return 0; char* q = s; while (true) { char x = *q; if (!x) return 0; if (((u8)x >= 0x81 && (u8)x <= 0x9f || (u8)x >= 0xe0 && (u8)x <= 0xfc) && q[1]) { q += 2; continue; } int y = x; if (y == c) return q; q++; } } }
