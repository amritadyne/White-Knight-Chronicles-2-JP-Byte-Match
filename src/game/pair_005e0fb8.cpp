#include "wkc2.h"
static inline bool eq(s16 a, s16 b) { return a == b; }
struct S { char p[32]; s16 a, b; char q[8]; int n; char r[12]; u32 f; s16 ga() { return a; } s16 gb() { return b; } };
extern "C" void fn_005e0fb8(S* s, s16 v) { if (v == s->ga() || v == s->gb()) return; s->b = v; s->n = 0; s->f |= 2; }
