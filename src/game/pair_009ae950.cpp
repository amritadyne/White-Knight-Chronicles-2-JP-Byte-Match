#include "wkc2.h"
struct S { u32 v; }; extern "C" u32 fn_00bccce0(void*);
extern "C" void fn_009ae950(S* s) { s->v = fn_00bccce0(0) / 100 % 0x7fffff; }
