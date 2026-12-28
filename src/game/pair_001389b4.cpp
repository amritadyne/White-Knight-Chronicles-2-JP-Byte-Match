#include "wkc2.h"
struct G { char p[132]; void* m; }; struct K1 { u64 z; u64 lim; }; extern "C" { extern G* g_001389b4_0; extern K1 g_001389b4_1; int fn_00129564(void*, u64*); u64 fn_0007bb20(); }
extern "C" {
extern "C" int fn_001389b4(u64* a, u64* b) { if (!a) return 0; u64 t; if (b) t = *b; else if (fn_00129564(g_001389b4_0->m, &t)) t = fn_0007bb20(); u64 v = *a; u64 d = v > t ? v - t : t - v; return d <= g_001389b4_1.lim; }
}
