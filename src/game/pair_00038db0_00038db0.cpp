#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
extern u8 g_011af480[]; extern char g_011aff30[]; void fn_0007240c(char*, void*, int, int); void* fn_000769b4(void*, const char*, int, int, int, int);int __attribute__((noinline)) stub_0003841c(void* a, void* b, int* c) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" u32 fn_00038db0(void* a, void* n, int* o) { *o = 0; if (!a) return 0; char b[256] = ""; fn_0007240c(b, n, -1, 0); return (u32)stub_0003841c(a, fn_000769b4(g_011aff30, b, 0, -1, 0, 0), o); }
