#include "wkc2.h"
struct FL { u64 a:56; u64 f:1; u64 b:7; }; struct W { char p[856760]; FL f; }; struct SS { char p[124]; void* a; W* w; void* b; }; extern "C" { extern bool g_00105954_0, g_00105954_1, g_00105954_2; extern SS* g_00105954_3; int fn_0012785c(void*); void fn_000dbcac(void*, float, float, float, float, float, float); }
extern "C" {
extern "C" void fn_00105954() { if (g_00105954_0) return; if (!g_00105954_1) return; if (!g_00105954_2) return; g_00105954_3->w->f.f = 1; if (!g_00105954_3->b) return; if (!fn_0012785c(g_00105954_3->b)) return; if (g_00105954_3->a) fn_000dbcac(g_00105954_3->a, 0.1f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f); }
}
