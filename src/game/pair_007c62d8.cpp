#include "wkc2.h"
extern "C" { void fn_00077d04(void*, void*, int); void fn_00078b9c(void*); struct M { vec a, b, c, d; }; struct G { void* p; }; extern G g_007c62d8_0;
static void __attribute__((noinline)) stub_007c6160(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_007c60e0(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_007c62d8(void** a) { if (*a) { M m; m.d = (vec){0,0,0,0}; m.a = (vec){0,0,0,0}; m.c = (vec){0,0,0,0}; m.b = (vec){0,0,0,0};  fn_00077d04(&m, *a, 64); fn_00078b9c(&m); stub_007c6160(g_007c62d8_0.p, &m); return; } stub_007c60e0(g_007c62d8_0.p); } }
