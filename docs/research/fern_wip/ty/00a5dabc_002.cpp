// flags: -O2
#include "wkc2.h"
extern "C" { int fn_00a4163c(void*, char*); int fn_00a4176c(void*, char*); int fn_00a4189c(void*, char*); }
int f_00a5dabc(void* h, char* o) { if (fn_00a4163c(h, o + 0) && fn_00a4176c(h, o + 4) && fn_00a4163c(h, o + 8) && fn_00a4189c(h, o + 12)) return 0; return -21; }
