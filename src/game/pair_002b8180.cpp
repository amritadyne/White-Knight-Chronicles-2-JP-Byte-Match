#include "wkc2.h"
extern "C" void fn_002bd8b4(void*); extern "C" void fn_002bb674(void*); static inline bool del(void* b) { if (!b) return false; fn_002bd8b4(b); return true; } struct S { char p[6424]; void* a; void* b; };
extern "C" void fn_002b8180(S* s) { if (__builtin_expect(s->b != 0, 0)) fn_002bd8b4(s->b); if (s->a) fn_002bb674(s->a); }
