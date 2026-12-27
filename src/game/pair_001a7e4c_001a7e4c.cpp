#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
float fn_00041b94(void*);struct R { u64 v; }; struct N { char p[20]; float a, b; };R* __attribute__((noinline)) stub_0019fd14(void* a) { g_any++; return (R*)g_any; }
N* __attribute__((noinline)) stub_001a7dac(void* a, int b, void* c) { g_any++; return (N*)g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" int fn_001a7e4c(char* a, int k, void* x) { if ((u32)(stub_0019fd14(x)->v >> 63)) return 0; N* n = stub_001a7dac(a, k, x); if (!n) return 0; if (k > 2) n->a = fn_00041b94(a + 16); n->b = -1.0f; return 1; }
