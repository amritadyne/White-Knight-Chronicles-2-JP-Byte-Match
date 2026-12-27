#include "wkc2.h"
struct E { int z; u32 m; }; extern const u32 g_005a2a64_0[][2]; struct S { char p[256]; float a[9]; float b[9]; };
extern "C" u8 fn_005a2a64(S* s) { u8 m = 0; const E* e = (const E*)g_005a2a64_0; for (int i = 0; i < 4; i++) if (s->a[i] + s->b[i] < 0.0f) m |= e[i].m; return m; }
