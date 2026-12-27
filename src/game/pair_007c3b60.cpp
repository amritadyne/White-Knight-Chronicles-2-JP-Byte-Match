#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_007c246c(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { void fn_0004dfc8(void*, u32, int, int, int); struct S { char p[206]; u16 k; }; struct W { char p[404]; u32 v; };
static inline void on(W* w, u32 v, int id) { fn_0004dfc8(w, v, id, 1, 1); }
extern "C" void fn_007c3b60(S* s, W* w) { u32 v = w->v; fn_0004dfc8(w, v, 467, 1, 0); fn_0004dfc8(w, v, 468, 1, 0); fn_0004dfc8(w, v, 469, 1, 0); if (!(u8)stub_007c246c(s)) { fn_0004dfc8(w, v, 467, 1, 1); return; } if (s->k == 1) { fn_0004dfc8(w, v, 468, 1, 1); return; } fn_0004dfc8(w, v, 469, 1, 1); } }
