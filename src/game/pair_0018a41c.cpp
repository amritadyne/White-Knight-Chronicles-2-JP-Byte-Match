#include "wkc2.h"
extern "C" struct S { char p[94]; u16 k; }; static inline void inc(u16& x) { x++; } extern "C" void fn_0018a41c(S* s) { inc(s->k); }
