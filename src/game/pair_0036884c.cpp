#include "wkc2.h"
struct S { int k; }; extern "C" int fn_00075014(int); extern "C" void fn_00074fc0(int, int);
extern "C" int fn_0036884c(void* z, S* s) { if (s->k == 1) s->k = 2; if (fn_00075014(4107) == 1) fn_00074fc0(4107, 2); return 1; }
