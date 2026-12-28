#include "wkc2.h"
inline bool Bl(s64 v) { return v; } struct F { u32 a:1; u32 b:31; }; struct S { u32 z[2]; void* o; u32 y[2]; F f; }; extern "C" { int fn_0008c02c(void*, void*, void*, void*, void*, u8); int fn_0008d75c(void*, void*, void*, void*, void*, u8); } extern "C" static void* __attribute__((noinline)) stub_00044544(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" int fn_000445ac(S* s, void* a, void* b, void* c, void* d, u8 e) { void* p = stub_00044544(s); if (!p) return 0; int r; if (Bl(s->f.a)) r = fn_0008c02c(p, a, b, c, d, e); else r = fn_0008d75c(p, a, b, c, d, e); s->o = a; return r; }
}
