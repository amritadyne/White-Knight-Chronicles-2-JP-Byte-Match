#include "wkc2.h"
struct E { u32 a, b; u32 k; }; extern "C" { E g_0002ccc0_0[64]; }
extern "C" {
extern "C" u32 fn_0002ccc0() { u32 r = 0; for (E* e = &g_0002ccc0_0[0]; e != &g_0002ccc0_0[0] + 13; e++) if (e->k - 1 <= 1) r += e->a; return r; }
}
