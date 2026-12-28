#include "wkc2.h"
extern "C" int fn_00b90a28(int, int, u32, int);
extern "C" int fn_00b98f34(int f, int p, int n) { int r = fn_00b90a28(p, 1, (u32)n, (int)f); if (r != n) f = 0; return (int)f; }
// as .fn_00b98f34 00b98f34
