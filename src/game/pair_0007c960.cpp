#include "wkc2.h"
#include "wkc2.h"
static inline bool ld(const char* p) { u8 c = *p; return (c >= 0x81 && c <= 0x9f) || (c >= 0xe0 && c <= 0xfc); }
static inline int low(char c) { return c >= 65 && c <= 90 ? 32 + c : c; }
extern "C" int fn_0007c960(const char* a, const char* b) { if (!a) return 0; if (!b) return 0; while (*b) { if (ld(b) && b[1]) { if (*(const s16*)a != *(const s16*)(int)*b) return 0; a += 2; b += 2; } else { if (low(*a) != low(*b)) return 0; a++; b++; } } return 1; }
