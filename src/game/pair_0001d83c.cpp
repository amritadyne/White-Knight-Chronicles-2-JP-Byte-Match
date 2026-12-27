#include "wkc2.h"
extern "C" int fn_00bc3140(void*); extern "C" void fn_00bc31a0(void*, int);
extern "C" void fn_0001d83c(void* z, void* s, int b) { int r = fn_00bc3140(s); if (!(r & 16) && r) { if (b) fn_00bc31a0(s, 0); else fn_00bc31a0(s, 1); } }
