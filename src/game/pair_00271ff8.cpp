#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" struct S { union { u16 h; vf4 a; }; vf4 b; union { int c; vf4 d; }; }; extern "C" void fn_00271ff8(S* s) { s->c = 0; __builtin_memset(s, 0, 48); s->h = 255; }
