extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32);
struct T { int x[4]; char* b; u32 cap; u32 cur; };
void* f(T* t, void* s, u32 n) { u32 m = (n + 15) & ~15; char* p = t->b + t->cur; void* r = 0; if (m + t->cur <= t->cap) { r = p; fn_00bc8580(p, s, m & ~15); t->cur += m; } return r; }
// as ._Z1fP1TPvj 00b3f3f8
