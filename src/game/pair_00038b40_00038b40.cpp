#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
extern u8 g_011af480[]; extern char g_011aff30[], g_011b0b30[]; void fn_0007240c(char*, void*, int, int); u32 fn_000769b4(void*, const char*, int, int, int, int);u32 __attribute__((noinline)) stub_0003838c(void* a, void* b) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" u32 fn_00038b40(void* a, void* n) { u32 r = 0; if (n) { u64 k; char b[256] = ""; fn_0007240c(b, n, -1, 0); u32 h = fn_000769b4(g_011aff30, b, 0, -1, 0, 0); u32 i = fn_000769b4(g_011b0b30, b, 0, -1, 0, 0); k = ((u64)i << 32) | h; r = stub_0003838c(a, &k); } return r; }
