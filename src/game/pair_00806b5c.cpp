#include "wkc2.h"
struct Y; struct N { char p[404]; Y* k404; };
struct S;
extern "C" u32 fn_00048e64(N*, u32, u32);
extern "C" void fn_0004fbe4(N*, Y*, u32, float, float, int);
extern "C" u8 fn_0004fff4(N*, Y*, u32);
extern "C" u8 fn_000438ac(N*, S*);
extern "C" void fn_000501c4(N*, Y*, u32, int, float, int);
extern "C" s16 fn_0004e248(N*, Y*, u32, int);
extern "C" s16 fn_0004e20c(N*, Y*, u32, int);
extern "C" void fn_0004e4d4(N*, Y*, u32, s16, s16);
extern float g_011af8c4; struct S { char p[8]; s16 w[14]; s16 h36; char p1[9382]; u32 k9420; char p2[74]; s16 h9498, h9500; };
extern "C" int fn_00806b5c(S* s, int z, N* n) { if (!n) return 1; Y* y = n->k404; if (fn_000438ac(n, s)) { fn_000501c4(n, y, 50, 377, 0.15f, 1); fn_0004fbe4(n, y, 50, 1.0f, 0.15f, 1); return 2; } if (fn_0004fff4(n, y, 50)) return 2; u32 v = fn_00048e64(n, 63, 900) + s->w[s->h36 * 38 + 17]; s->h9498 = fn_0004e248(n, y, v, 0); s->h9500 = fn_0004e20c(n, y, v, 0); fn_0004e4d4(n, y, s->k9420, s->h9498 - 38, s->h9500 - 28); fn_0004fbe4(n, y, s->k9420, 1.0f, g_011af8c4 * 2, 1); return 3; }
