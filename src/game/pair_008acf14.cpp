#include "wkc2.h"
extern "C" struct S { char p[4400]; u64 a : 45, b : 1, c : 18; u8 t; }; extern "C" void fn_008acf14(S* s, u64 k) { s->b = k; if (k) s->t = 3; }
