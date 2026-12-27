#include "wkc2.h"
extern "C" u32 fn_00bccce0(void*);
extern "C" void fn_00968db0(u32* s) { *s = fn_00bccce0(0) / 100 % 32767; }
