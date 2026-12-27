#include "wkc2.h"
extern "C" static inline u32 mk(int z) { return (z << 3) | 0x1000; } struct T { char p[8]; int x, y; int z; u32 f; }; extern "C" void fn_00825c54(int, int, T* t, int x, int y, int z) { if (!t) return; t->y = y; t->x = x; u32 o = t->f & 7; u32 v = mk(z); t->f = o | v; }
