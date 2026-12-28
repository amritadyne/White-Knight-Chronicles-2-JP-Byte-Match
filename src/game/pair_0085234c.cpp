#include "wkc2.h"
struct Lk { char p[24]; u64 z : 32; bool a : 1; bool b : 1; u64 y : 30; }; struct S { char p[596]; u32 a, b; }; struct Gb { char p[176]; void* m; void* n; }; struct R { u32 z; u32 k; }; extern "C" { extern Gb* g_0085234c_0; void* fn_0083f810(void*, u32); void fn_0083faa8(void*, void*, int); bool fn_00bc97c0(void*, Lk*, u8); bool fn_00bc97d0(void*, u32); } extern "C" static R* __attribute__((noinline)) stub_008522ac(Lk* p0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_0085234c(S* s, int a, void* w, u8 k) { fn_0083faa8(w, fn_0083f810(w, s->a), 1); Lk l; if (fn_00bc97c0(g_0085234c_0->m, &l, k) && l.a && !l.b) { void* m = g_0085234c_0->n; R* r = stub_008522ac(&l); if (r && !fn_00bc97d0(m, r->k)) fn_0083faa8(w, fn_0083f810(w, s->b), 1); } }
}
