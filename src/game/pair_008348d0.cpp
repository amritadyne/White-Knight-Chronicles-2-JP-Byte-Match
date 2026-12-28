#include "wkc2.h"
extern "C" void fn_00bc8110(void*, u32, u32, int, bool); struct O { char p[404]; int h; }; struct S { char p[272]; O o; };
extern "C" {
extern "C" static inline void go(O* o) { if (!o) return; int a[4]; a[0] = -1; a[1] = 2; a[2] = 3; a[3] = -1; u32 h = o->h; int* p = &a[1]; while (*p >= 0) fn_00bc8110(o, h, (u32)(*p++), 16, true); } void fn_008348d0(S* s) { go(&s->o); }
}
