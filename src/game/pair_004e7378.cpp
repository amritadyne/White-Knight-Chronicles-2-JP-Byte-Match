#include "wkc2.h"
struct C2 { u32 a, b; }; struct E { u32 z; u32 a4; char p[248]; char n[64]; u32 a320; }; struct F { char p[1480]; u64 z : 36; u64 a : 1; u64 y : 2; u64 b : 1; u64 w : 24; }; struct R { char p[44]; F* f; }; extern "C" { extern R* g_004e7378_0; extern E* g_004e7378_1; extern const char g_004e7378_2[], g_004e7378_3[]; int fn_0003f9e4(C2*); u32 fn_00036144(const char*, u32); void fn_005170e0(char*, const char*); }
extern "C" {
extern "C" int fn_004e7378(C2* s) { if (!fn_0003f9e4(s++)) { g_004e7378_0->f->a = 0; return 1; } if (!fn_0003f9e4(s)) { g_004e7378_0->f->a = 1; return 1; } g_004e7378_0->f->b = 1; g_004e7378_0->f->a = 0; u32 h = fn_00036144(g_004e7378_2, g_004e7378_1->a4); g_004e7378_1->a320 = h; fn_005170e0(g_004e7378_1->n, g_004e7378_3); return 1; }
}
