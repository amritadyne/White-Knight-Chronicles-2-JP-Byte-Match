#include "wkc2.h"

extern "C" int fn_0007c798(const char* a, const char* b) { if (!a || !b) return 0; while (*a == *b) { if (!*b) return 1; a++; b++; } return 0; }
