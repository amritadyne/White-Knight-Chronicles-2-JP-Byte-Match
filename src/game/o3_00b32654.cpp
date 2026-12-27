extern "C" void stub_any();
#include "wkc2.h"
struct T_00b32654 { int x; u32 base; int y; u32 lo, hi; };
void* f_00b32654(T_00b32654* t, u32 n) { n = ((n + 15) & ~15) + 16; if (t->hi - t->lo < n) return 0; if (t->hi & 15) t->hi &= ~15; t->hi -= n; return (void*)(t->hi + t->base); }
// as ._Z10f_00b32654P10T_00b32654j 00b32654
