#include "wkc2.h"
extern "C" { void* fn_005a5e48(u32, int); u16* fn_005b02b4(void*); int fn_005b0004(void*); }
extern "C" {
extern "C" int fn_00558108(u32 a, float f) { void* o = fn_005a5e48(a, 0); if (!o) return 0; u16* t = fn_005b02b4(o); if (!t) return 0; int i = fn_005b0004(o) - 1; for (;;) { if ((float)t[i] <= f) return (u8)i; i--; } }
}
