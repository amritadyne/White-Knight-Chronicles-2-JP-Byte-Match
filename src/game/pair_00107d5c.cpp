#include "wkc2.h"
extern "C" struct G { char p[168]; void* m; }; struct T { char p[32]; s64 b; s64 e; char q[24]; }; extern "C" { extern G* g_014a54b8; u8 fn_0014e780(void*, void*, T*, int*, int); u32 fn_00107d5c(void*, void* a) { T t; int k; if (a && fn_0014e780(g_014a54b8->m, a, &t, &k, 0) && !k && t.e && t.e > t.b) return (u64)(t.e - t.b) / 86400000; return 0; } }
