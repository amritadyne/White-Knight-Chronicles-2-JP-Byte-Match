#include "wkc2.h"
extern "C" { u32 fn_00571aa4(u32, u32); bool fn_00575ee0(u32, u32, int); } struct S { u32 z; u32 h; };
extern "C" {
extern "C" u32 fn_0056f848(S* s, int k) { u32 n = 0; s64 i = 0; do { u32 p = fn_00571aa4(s->h, (u32)i++); if (p) if (fn_00575ee0(s->h, p, k)) n++; } while (i != 16); return n; }
}
