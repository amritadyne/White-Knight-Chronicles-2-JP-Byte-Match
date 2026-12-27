#include "wkc2.h"

extern "C" int fn_0007c724(const char* a, const char* b) { if (!a || !b) return 0; while (*a == *b) { if (!*a) return 0; a++; b++; } return (u8)*a - (u8)*b; }
