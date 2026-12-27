#include "wkc2.h"
extern "C" struct S { int a[9]; union { int w; u16 h; }; int x; }; extern "C" void fn_00207edc(S* s) { __builtin_memset(s, 0, 44); s->h = 10; }
