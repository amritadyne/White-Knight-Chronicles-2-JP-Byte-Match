#include "wkc2.h"
struct C2 { u32 a, b; }; struct R { u32 z[2]; void* o; }; struct Q1 { u32 z[3]; u32 a : 24; u32 f : 7; u32 b : 1; }; extern "C" { extern R* g_004eae70_0; extern const char g_004eae70_1[]; int fn_0003f9e4(C2*); const char* fn_0003faac(C2*); void* fn_002aeebc(void*); u32 fn_000769b4(const char*, const char*, int, int, int, int); Q1* fn_002beb54(void*, u32); }
extern "C" {
extern "C" int fn_004eae70(C2* s) { const char* n = fn_0003faac(s++); int k = fn_0003f9e4(s); void* o = g_004eae70_0->o; if (!o) return 0; void* t = fn_002aeebc(o); if (!t) return 0; Q1* q = fn_002beb54(t, fn_000769b4(g_004eae70_1, n, 0, -1, 0, 0)); if (!q) return 0; q->f = k != 0; return 1; }
}
