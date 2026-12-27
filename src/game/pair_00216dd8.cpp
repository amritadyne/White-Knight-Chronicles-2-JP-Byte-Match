#include "wkc2.h"
#include "wkc2.h"
struct C { void* a; void* b; }; extern C* g_014fae3c;
struct H { char z[208]; vector float p; }; extern "C" { u32 fn_002e9830(void*); H* fn_001684d8(void*, u32); __attribute__((noinline)) void stub_00214794(void* s, vector float v, float a, float b, float c) { asm volatile("" : : "r"(s), "v"(v), "f"(a), "f"(b), "f"(c)); } }
extern "C" void fn_00216dd8(void* s, float a, float b, float c) { void* x = g_014fae3c->a; void* y = g_014fae3c->b; if (!x) return; H* h = fn_001684d8(y, fn_002e9830(x)); if (h) stub_00214794(s, h->p, a, b, c); }
