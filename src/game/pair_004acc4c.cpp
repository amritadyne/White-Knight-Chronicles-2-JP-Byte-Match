#include "wkc2.h"
static inline u32 zi_004acc4c(u32 v) { return v; } static inline void* zp_004acc4c(u32 v) { return (void*)v; } struct S { char p[72]; void* a; char q[36]; u32 b, c; }; extern "C" bool fn_0037a360(void*); extern "C" static int __attribute__((noinline)) stub_004ab1c0(S* p0, u32 p1, u32 p2, void* p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

extern "C" {
extern "C" S* fn_004acc4c(S* s, void* k) { void* a = s->a; if (zi_004acc4c((u32)(a)) == 0|| !s->b || !s->c) return (S*)(0); if (!fn_0037a360(a)) return (S*)(0); return (S*)(stub_004ab1c0(s, s->b, s->c, k)); }
}
