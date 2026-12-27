#include "wkc2.h"
#include "wkc2.h"
struct Gg { char z[96]; void* w; }; extern Gg* g_014a54b8; extern const char g_0142f4f0[]; struct S { char p0[272]; int m; };
extern "C" { static void __attribute__((noinline)) stub_0080d7a0(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void* fn_0008a37c(void*, int); void fn_0008e024(void*, const char*); void fn_000460cc(int*); }
extern "C" int fn_0080ddb4(S* s) { void* w = g_014a54b8->w; int a[4]; a[0] = 5; a[1] = 9; a[2] = 10; a[3] = -1; for (int* p = a; *p != -1; p++) { void* r = fn_0008a37c(w, *p); if (r) fn_0008e024(r, g_0142f4f0); } stub_0080d7a0(s); fn_000460cc(&s->m); return 1; }
