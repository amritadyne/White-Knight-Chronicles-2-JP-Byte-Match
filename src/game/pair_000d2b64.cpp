#include "wkc2.h"
extern "C" void fn_00bc46c0(void*, int, int, u32, u32, u32); struct S { char p[192]; u32 f; };
extern "C" {
extern "C" int fn_000d2b64(S* s, void* k) { u32 f = s->f; if (!f) return 0; int a, b, c, r; if (f & 1) { a = 7; b = 4; c = 2; r = 1; } else { a = 2; b = 2; c = 1; r = 0; } fn_00bc46c0(k, 4, 0, a & 7, b & 6, c & 3); return r; }
}
