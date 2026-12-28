#include "wkc2.h"
extern "C" { void fn_0004cffc(int, int, int, int); void fn_0004ea9c(int, int, int, int, int); void fn_006aea08(int o, int a, int b, int c, short k, u16 m, u16 n) { fn_0004cffc(a, b, c, 1); int k2 = k; int d = m - n; if (k2 == 0) fn_0004ea9c(a, b, c, 0, 0); else if (k2 >= d) fn_0004ea9c(a, b, c, 1, 0); } }
