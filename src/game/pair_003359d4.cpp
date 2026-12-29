#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct mem_pool { u32 a, b, c; mem_pool(int) __asm__("fn_0002b48c"); }; void* operator new(__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002baf8"); void* operator new[](__SIZE_TYPE__, mem_pool) throw() __asm__("fn_0002ba04");
struct V4 { const char* s; u32 len; u32 t; union { u32 i; float f; }; }; struct E { const char* s; union { u32 i; float f; }; u8 t; }; struct T { E* e; u32 z; u32 n; int p[2]; V4* k20; u32 k24; };
extern "C" { extern V4 g_014a54cc; u32 fn_00bc2f00(const char*); void* fn_00bc2f30(void*, int, u32); void* fn_0002b9a0(mem_pool, u32, int); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00333b50(T* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

static inline V4 mk(const char* s, u32 t, u32 i) { V4 v; v.s = s; v.len = s ? fn_00bc2f00(s) : 0; v.t = t; v.i = i; return v; } static inline V4 mf(const char* s, u32 t, float i) { V4 v; v.s = s; v.len = s ? fn_00bc2f00(s) : 0; v.t = t; v.f = i; return v; }
extern "C" int fn_003359d4(T* s) { stub_00333b50(s); if (!s->n) return 0; E* e = s->e; u32 z = (s->n * 16 + 32) | 16; s->k24 = z; V4* v = (V4*)fn_0002b9a0(mem_pool(14), z, 0); fn_00bc2f30(v, 0, z); V4* w = v; for (u32 i = 0; i < s->n; i++, w++, e++) { switch (e->t) { case 1: *w = mk(e->s, 2, e->i); break; case 2: *w = mk(e->s, 0, e->i); break; case 3: *w = mf(e->s, 1, e->f); break; } } w[1] = g_014a54cc; s->k20 = v; return 1; }