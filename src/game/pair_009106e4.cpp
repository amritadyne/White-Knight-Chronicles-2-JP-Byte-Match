#include "wkc2.h"
struct R { char p[8]; u32* v; }; struct S { char p[36]; int k; }; extern "C" { int fn_008f5bbc(u32); int fn_00bcbb10(u32); R* fn_00bcbb20(void*, u16, int); } extern "C" static void* __attribute__((noinline)) stub_009106cc(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_009106e4(S* s) { void* m = stub_009106cc(s); R* r = fn_00bcbb20(m, fn_00bcbb10(fn_008f5bbc(s->k)), 0); if (!r) return 0; if (r->v && *r->v) return *r->v; return (u32)""; }
}
