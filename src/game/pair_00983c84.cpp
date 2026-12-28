#include "wkc2.h"
extern "C" { char* fn_00b2e4dc(int, int); void fn_00b2e380(void*, void*); extern struct { u32 a, b; } g_00983c84_0; } struct S { u32 n; void* p; }; static inline void rel(void* p, u32 n) { if (p && n) fn_00b2e380(p, (void*)n); }
extern "C" {
extern "C" void fn_00983c84(S* s) { g_00983c84_0.b = 0; char* p = fn_00b2e4dc(1, 8); if (!p) return; *p = 0; rel(s->p, (u32)s->n); s->p = p; *(int*)&s->n = 1; }
}
