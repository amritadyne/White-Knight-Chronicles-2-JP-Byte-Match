#include "wkc2.h"
extern "C" struct H2 { u16 a, b; void set(u32 v) { a = v; b = v >> 16; } };struct S { char p[12]; H2 h; char q[8]; u8 k; }; extern "C" void fn_005c23a8(S* s, u32 v, u8 k) { s->h.set(v); s->k = k; }
