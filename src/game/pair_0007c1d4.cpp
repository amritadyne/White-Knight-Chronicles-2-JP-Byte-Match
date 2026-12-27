#include "wkc2.h"

extern "C" int fn_0007c1d4(const void* a_, const u8* b) { const u8* a = (const u8*)a_; if (!a_ || !b) return 0; int c = *a; int d = *b; while (c == d) { c = *++a; d = *++b; } return c - d; }
