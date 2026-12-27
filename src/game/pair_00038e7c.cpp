#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_000384bc(void* a0, u64* a1, int* a2) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }
extern "C" void* fn_00bc2f30(void*, int, u32); extern "C" { extern u8 g_011af480[]; extern char g_011aff30[], g_011b0b30[]; void fn_0007240c(char*, void*, int, int); u32 fn_000769b4(void*, const char*, int, int, int, int);
extern "C" u32 fn_00038e7c(void* a, void* n, int* o) { u32 r = 0; *o = 0; if (a) { u64 k; char b[256] = ""; fn_0007240c(b, n, -1, 0); u32 h = fn_000769b4(g_011aff30, b, 0, -1, 0, 0); u32 i = fn_000769b4(g_011b0b30, b, 0, -1, 0, 0); k = ((u64)i << 32) | h; r = stub_000384bc(a, &k, o); } return r; } }
