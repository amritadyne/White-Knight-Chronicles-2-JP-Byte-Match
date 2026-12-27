#include "wkc2.h"
struct W { char p[404]; u32 v; }; struct S { char p[37120]; int k; }; struct G { float a[6], z; }; extern G g_01509ca4; extern "C" void fn_0004fb48(void*, u32, int, float, float, float, int); extern "C" u8 fn_0004ff0c(void*, u32, int); 
extern "C" int fn_007209b8(S* s, int z, W* w) { u32 v = w->v; if (s->k == 1) { fn_0004fb48(w, v, 1057, 0.0f, 1.0f, g_01509ca4.z, 4); s->k = 2; return 2; } if (s->k != 2) { if (s->k != 3) return 2; s->k = 1; return 3; } if (fn_0004ff0c(w, v, 808)) return 2; s->k = 3; return 2; }
