#include "wkc2.h"
extern "C" struct S { char p[6048]; u64 a : 9, b : 1, c : 6, d : 8, e : 40; }; extern "C" void fn_00927ca4(S* s, u8 v) { s->b = 1; s->d = v; }
