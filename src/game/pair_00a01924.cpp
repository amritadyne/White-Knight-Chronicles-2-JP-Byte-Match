#include "wkc2.h"
#include "wkc2.h"
struct S { void* h; bool on; int k; };
extern "C" { static void __attribute__((noinline)) stub_00a00da8(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { int fn_009bfff8(void*); int fn_009c0fe0(void*, int, int, int, int); void fn_009c0408(void*, int); }
extern "C" int fn_00a01924(S* s) { stub_00a00da8(s); if (!s->on) return 0; void* h = s->h; if (fn_009bfff8(h) != 2 || 0 <= fn_009c0fe0(h, 0, 0, 1, 0)) { if (fn_009bfff8(h) == 2) return 1; } fn_009c0408(h, s->k); s->on = 0; return 0; }
