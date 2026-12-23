extern "C" void stub_any();
#include "wkc2.h"
struct T { int z; char* base; int y; volatile u32 cur; u32 cap; u32 last; bool set; bool fit(u32 n) const { return n + (cur + 256) < cap; } };
void* f(T* t, u32 n) { if (!t->fit(n)) return 0; u32 c = t->cur; char* b = (char*)t->base; b += c; t->last = c; t->cur = n + c; t->set = true; return b; }
// as ._Z1fP1Tj 00b3258c
