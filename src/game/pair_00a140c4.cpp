#include "wkc2.h"
extern "C" int fn_00a1530c(int, void*);
extern "C" u32 fn_00a140c4(int a, int* o) { u32 r = 2; if (o) { *o = 0; int k = fn_00a1530c(a, o); r = k; if (k) r = k != 53006 ? k : 0; } return r; }
