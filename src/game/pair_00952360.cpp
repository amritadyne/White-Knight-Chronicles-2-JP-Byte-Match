#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" typedef void (*F)(bool); struct E { int z; F f; }; struct S { E e[19]; u32 v; u32 m; }; extern "C" void fn_00952360(S* s) { for (int i = 0; i < 19; i++) { u32 b = 1 << i; if (b & s->m) { F f = s->e[i].f; if (f) f(!id((b & s->v) != 0)); } } }
