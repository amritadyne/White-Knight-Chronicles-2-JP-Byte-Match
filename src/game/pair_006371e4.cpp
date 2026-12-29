#include "wkc2.h"
struct Y; struct N { char p[404]; Y* k404; };
extern "C" u32 fn_00048e64(N*, u32, u32);
extern "C" void fn_0004fbe4(N*, Y*, u32, float, float, int);
extern "C" u8 fn_0004fff4(N*, Y*, u32);
extern "C" void fn_0004dfc8(N*, Y*, u32, int, int);
extern "C" void fn_0004e6c8(N*, Y*, u32, s16, s16);
extern "C" void fn_00044168(N*, Y*, u32, float);
extern "C" void fn_0004fe48(N*, Y*, u32);
extern "C" void fn_0004fb48(N*, Y*, u32, float, float, float, int);
extern "C" void fn_0004e784(N*, Y*, u32, int);
extern float g_011af8e0; struct S { char p[36]; u32 b31:1, z:31; u32 k40; s16 h44, h46; char p1[80]; u32 k128; char p2[58]; u16 h190; char p3[6]; u16 h198; char p4[6]; u16 h206; int k208; };
extern "C" int fn_006371e4(S* s, int z, N* n) { if (!n) return 1; Y* y = n->k404; if (!s->b31) { fn_0004dfc8(n, y, fn_00048e64(n, s->h198, 800), 1, 1); fn_0004e6c8(n, y, s->k128, s->h44, s->h46); if (s->k208 == 0) fn_00044168(n, y, 142, 1.0f); else if (s->k208 == 1) fn_0004e784(n, y, s->h190, 111); fn_00044168(n, y, s->h206, 1.0f); fn_0004fe48(n, y, s->h190); fn_00044168(n, y, s->h190, 1.0f); s->b31 = 1; return 2; } if (fn_0004fff4(n, y, s->h190)) return 2; fn_0004fb48(n, y, s->k128, 0.0f, 1.0f, g_011af8e0, 1); s->b31 = 0; return 3; }
