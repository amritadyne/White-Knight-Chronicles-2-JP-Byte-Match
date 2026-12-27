#include "wkc2.h"
#include "wkc2.h"
struct SV; struct WW { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void f(void*); char z[12]; u8 k; }; struct GG { WW* w; int z[2]; void* h; }; extern GG g_0152ddd8; extern "C" const char* fn_00bca9a0(SV*);
extern "C" { static void* __attribute__((noinline)) stub_0099dfb0(void* p0, const char* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_009a0644(SV* v) { WW* w = g_0152ddd8.w; int r = 0; if (w && (w->k == 1 || w->k == 6)) { const char* c = fn_00bca9a0(v); g_0152ddd8.w->f(stub_0099dfb0(g_0152ddd8.h, c)); r = 1; } return r; }
