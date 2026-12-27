#include "wkc2.h"
struct S { char p[4384]; u32 a; u32 b[16]; u8 k; };
extern "C" void fn_0080d228(S* s, u32 v) { if (s->k <= 15) { s->b[s->k] = s->a; s->a = v; s->k++; } }
