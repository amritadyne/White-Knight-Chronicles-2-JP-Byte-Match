#include "wkc2.h"
struct C2 { u32 a, b; }; struct Fg { bool b : 1; u64 y : 63; }; extern "C" { int fn_00041b4c(C2*); const char* fn_00041bd0(C2*); } extern "C" static Fg* __attribute__((noinline)) stub_0019fd14(void* p0) { Fg* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void* __attribute__((noinline)) stub_0019fd48(int p0, const char* p1, int* p2, int p3, void* p4) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }

extern "C" {
extern "C" void* fn_001a0274(C2* s, int n, void* x) { if (stub_0019fd14(x)->b) return 0; int a = fn_00041b4c(s++); const char* b = fn_00041bd0(s++); n -= 2; if ((u32)n > 4) return 0; int v[6]; for (int i = 0; i < n; i++) v[i] = fn_00041b4c(s++); return stub_0019fd48(a, b, v, n, x); }
}
