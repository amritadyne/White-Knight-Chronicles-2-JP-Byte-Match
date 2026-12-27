#include "wkc2.h"
struct E { int z; u32 m; }; extern const E g_005a2abc_0[]; struct S { char p[272]; float a[9]; float b[9]; };
extern "C" u8 fn_005a2abc(S* s) { u8 m = 0; const E* e = g_005a2abc_0 + 4; for (int i = 0; i < 5; i++) if (s->a[i] + s->b[i] < 0.0f) m |= e[i].m; return m; }
