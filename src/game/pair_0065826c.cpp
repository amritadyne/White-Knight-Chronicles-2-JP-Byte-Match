#include "wkc2.h"
struct S1b { u32 z; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; S1b* g() { return o ? o->s : 0; } }; struct Q { char p[284]; void* m; }; struct R { char p[32]; Q* q; }; struct S { const char* n; }; extern "C" { extern Gb* g_0065826c_0; extern R* g_0065826c_1; void fn_00bc31f0(char*, const char*); void fn_00078b9c(char*); void fn_005ed018(void*, char*); void fn_005ecfe4(void*); }
extern "C" {
extern "C" void fn_0065826c(S* s) { if (s->n) { if (!g_0065826c_0->g()) return; void* m = g_0065826c_1->q->m; if (!m) return; char n[128] __attribute__((aligned(16))) = {0}; fn_00bc31f0(n, s->n); fn_00078b9c(n); fn_005ed018(m, n); } else { void* m = g_0065826c_1->q->m; if (m) fn_005ecfe4(m); } }
}
