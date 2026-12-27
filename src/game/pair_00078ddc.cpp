#include "wkc2.h"
#include "wkc2.h"
extern "C" u32 fn_00078ddc(const u8* s, u32 n) { if (n) { u32 r = 0; int k = 0; for (u32 i = 0; i < n; i++) { if (k) { if ((s[i] & 0xc0) != 0x80) return r; k--; } else { s8 c = s[i]; r = i; if (c >= 0) { if (c == 19) return i; } else if ((c & 0xe0) == 0xc0) k = 1; else if ((c & 0xf0) == 0xe0) k = 2; else if ((c & 0xf8) == 0xf0) k = 3; else return i; } } if (k) return r; } return n; }
