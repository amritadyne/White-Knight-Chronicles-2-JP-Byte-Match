#include "wkc2.h"
int f(const char* a, const char* b) { for (; *a; a++, b++) { if (!*b) return 0; if (*a != *b) return 0; } bool r = *b != 0; return !r; }
// as ._Z1fPKcS0_ 00aa4884
