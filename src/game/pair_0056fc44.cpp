#include "wkc2.h"
extern "C" { u32 fn_00571aa4(u32, u32); int fn_00571bf0(u32, u32); } struct S { u32 z; u32 h; };
extern "C" {
extern "C" u32 fn_0056fc44(S* s, int k) { u32 h = s->h; u32 n = 0; s64 i = 0; do { u32 p = fn_00571aa4(h, (u32)i++); if (p) n += fn_00571bf0(h, p) == k; } while (i != 16); return n; }
}
