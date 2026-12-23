extern "C" void stub_any();
#include "wkc2.h"
struct T { int x; u32 base; int y; u32 lo, hi; };
void* f(T* t, u32 n) { n = ((n + 15) & ~15) + 16; if (t->hi - t->lo < n) return 0; if (t->hi & 15) t->hi &= ~15; t->hi -= n; return (void*)(t->hi + t->base); }
// as ._Z1fP1Tj 00b32654
