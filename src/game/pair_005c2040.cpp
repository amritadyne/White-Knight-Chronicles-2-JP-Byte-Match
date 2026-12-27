#include "wkc2.h"
extern "C" struct S { char p[20]; u16 k; }; static inline void add(u16& x, u16 v) { x += v; } extern "C" void fn_005c2040(S* s, u16 v) { add(s->k, v); }
