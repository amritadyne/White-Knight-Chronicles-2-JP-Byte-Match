#include "wkc2.h"
struct W { char z[2114]; u16 h; }; struct G { W* w; }; struct X { u16 h; u16 a, b, c; }; struct S { const char* n; };
extern "C" { extern G g_01509984; u32 fn_00073a50(); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); void fn_00078b9c(char*); void fn_0008a354(X*); void fn_0008cd9c(u32, char*, char*, X*, int);
static int __attribute__((noinline)) stub_00702960(W* a0, char* a1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
static int __attribute__((noinline)) stub_0070292c(W* a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; }
extern "C" int fn_0070356c(S* s) { if (s->n) { X x; char b[512]; char c[512]; u32 h = fn_00073a50(); fn_00bc2f30(c, 0, 512); fn_00bc2f30(b, 0, 512); fn_00bc31f0(c, s->n); fn_00078b9c(c); fn_0008a354(&x); x.h = g_01509984.w->h - 24; fn_0008cd9c(h, c, b, &x, 0); stub_00702960(g_01509984.w, b); } else stub_0070292c(g_01509984.w); } }
