#include "wkc2.h"
struct W { char z[527708]; u16 h; }; struct G { char z[16]; W* w; }; struct X { u16 h; u16 a, b, c; }; struct S { const char* n; };
extern "C" { extern G g_0150af08; u32 fn_00073a50(); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); void fn_00078b9c(char*); void fn_0008a354(X*); void fn_0008cd9c(u32, char*, char*, X*, int);
static int __attribute__((noinline)) stub_007cb778(W* a0, char* a1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static int __attribute__((noinline)) stub_007cb620(W* a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; }
extern "C" int fn_007cb870(S* s) { if (s->n) { X x; char b[512]; char c[512]; u32 h = fn_00073a50(); fn_00bc2f30(c, 0, 512); fn_00bc2f30(b, 0, 512); fn_00bc31f0(c, s->n); fn_00078b9c(c); fn_0008a354(&x); x.h = g_0150af08.w->h - 24; fn_0008cd9c(h, c, b, &x, 0); stub_007cb778(g_0150af08.w, b); } else stub_007cb620(g_0150af08.w); } }
