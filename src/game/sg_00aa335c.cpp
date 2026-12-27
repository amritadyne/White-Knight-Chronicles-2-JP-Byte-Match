#include "wkc2.h"
struct Gl_00aa335c { u32 z[10]; int m_40; }; extern Gl_00aa335c g_01538b14_;
extern "C" { void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); static int __attribute__((noinline)) stub_00a9c294(int*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } int fn_00a9c3ac(int); void fn_00a9e26c(int*, int, int, float); void fn_00aa28c4(int*, int, int); static void __attribute__((noinline)) stub_00aa2f84(int*, int, int, float) { __asm__ volatile ("" : : : "memory"); } }
void f_00aa335c(int k, int x, float v) { fn_00a92520(); int* b = (int*)__builtin_alloca(g_01538b14_.m_40 * 4); int n = stub_00a9c294(b, k, 1); fn_00a91634(); stub_00aa2f84(b, n, x, v); }
// as ._Z10f_00aa335ciif 00aa335c
