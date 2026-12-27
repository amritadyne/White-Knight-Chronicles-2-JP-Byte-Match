#include "wkc2.h"
extern "C" struct H2 { u16 a, b; void set(u32 v) { a = v; b = v >> 16; } };struct S { char p[12]; H2 h; }; extern "C" void fn_005c1eb8(S* s, u32 v) { s->h.set(v); }
