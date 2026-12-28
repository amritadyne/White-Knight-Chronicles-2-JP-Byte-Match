#include "wkc2.h"
struct C2 { u32 a, b; }; struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual u32 id(int); }; struct S1b { char p[268]; void* a; void* b; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" { extern Gb* g_0035b680_0; extern const char g_0035b680_1[]; u32 fn_0003f9e4(C2*); const char* fn_0003faac(C2*); u32 fn_000769b4(const char*, const char*, int, int, int, int); V* fn_003a0ba8(void*, u32); void fn_00401fe0(void*, u32); } extern "C" static bool __attribute__((noinline)) stub_00337188(u32 p0, C2* p1, void* p2) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_0035b680(C2* s, void* a) { if (stub_00337188(s[-1].b, s, a)) return 1; u32 k; if (s->a == 2) { const char* n = fn_0003faac(s); k = fn_000769b4(g_0035b680_1, n, 0, -1, 0, 0); } else k = fn_0003f9e4(s); S1b* g = g_0035b680_0->o->s; V* v = fn_003a0ba8(g->a, k); void* b = g->b; if (v) fn_00401fe0(b, v->id(0)); return 1; }
}
