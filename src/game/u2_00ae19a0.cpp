extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
struct T_00ae19a0 { u32 z[2]; u32 fmt; u16 ch; u16 y; u32 y2; u32 a20, a24, a28, a32; };
static inline bool ver(T_00ae19a0* t) { return t->ch == 3 || t->ch == 1; }
static inline bool szk(T_00ae19a0* t) { return t->a20 != 0 && t->a20 >= t->a24 * t->a28; }
int f_00ae19a0(T_00ae19a0* t) { bool m = t->fmt == 0x50534152; int ch = t->ch; bool a = true; if (ch != 3) a = ch == 1; bool b = t->a20 != 0 && t->a20 >= t->a24 * t->a28; bool c = t->a24 >= 30; bool d = t->a32 > 255; return m && a && b && c && d; }
// as ._Z10f_00ae19a0P10T_00ae19a0 00ae19a0
