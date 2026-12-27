#include "wkc2.h"
extern "C" struct S { char p[32]; u8 a, b; }; static inline void sw(u8& a, u8& b) { u8 t = a; a = b; b = t; } extern "C" void fn_005da7a8(S* s) { sw(s->a, s->b); }
