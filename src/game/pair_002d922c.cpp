#include "wkc2.h"

extern "C" void fn_002d922c(int* a, int* b, u16* c, u16* d) { *a ^= *b; *c ^= *d; *b ^= *a; *d ^= *c; *a ^= *b; *c ^= *d; }
