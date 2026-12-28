#include "wkc2.h"
struct T5 { u16 v[5][2]; }; struct S; struct M { int a, z; u16 b, c, d, e; }; extern "C" int fn_00bc8380(S*, void*, M); extern "C" const u16 g_011bac20[5][2];
extern "C" void fn_0083e174(void*, S* s, void* p, u8 k, int q) { if (k) { int i = 4; if (k <= 4) i = (u8)(k - 1); M m; T5 T_ = *(const T5*)g_011bac20; m.a = q; m.z = 0; m.d = 58; m.b = T_.v[i][0]; m.c = T_.v[i][1]; m.e = 58; fn_00bc8380(s, p, m); } }
