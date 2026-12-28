#include "wkc2.h"
extern "C" { bool fn_0055b318(void*) __attribute__((pure)); signed char fn_00559430(void*); u8 fn_005592c8(void*); }
extern "C" {
extern "C" int fn_0057dd40(void* o, u8 a, u8 f) { if (!o || !fn_0055b318(o)) return 0; if (!f) return 1; if ((f & 0x20) && fn_005592c8(o) != a) return 0; switch (fn_00559430(o)) { case 0: return f & 1; case 1: return (f >> 1) & 1; case 2: return (f >> 2) & 1; } return 0; }
}
