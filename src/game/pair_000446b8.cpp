#include "wkc2.h"
inline bool Bl(s64 v) { return v; } struct S { u32 z[2]; u32 id; u32 y[2]; u32 f:1; u32 ff:31; }; extern "C" { void fn_0008d31c(void*, u32, float*, int*, int); void fn_0008bb54(void*, u32, float*, int*, int, int); } extern "C" static void* __attribute__((noinline)) stub_00044544(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" float fn_000446b8(S* s) { if (!s) return 0.0f; void* t = stub_00044544(s); if (!t) return 0.0f; float a; int b; if (Bl(s->f)) fn_0008bb54(t, s->id, &a, &b, 0, 0); else fn_0008d31c(t, s->id, &a, &b, 0); return a; }
}
