#include "wkc2.h"
struct Gl_00aa3198 { u32 z[10]; int m_40; }; extern Gl_00aa3198 g_01538b14_;
extern "C" { int fn_00a9c320(int*, int, int); static int __attribute__((noinline)) stub_00a9fa18(int*, void*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00a9db64(void*, int); int fn_00a9c1c4(void*); void fn_00aa6dcc(void*, int); void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); int fn_00a9c294(int*, int, int); int fn_00a9c3ac(int); void fn_00a9e26c(int*, int, int, float); void fn_00aa28c4(int*, int, int); static void __attribute__((noinline)) stub_00aa2f84(int*, int, int, float) { __asm__ volatile ("" : : : "memory"); } }
void f_00aa3198(void* k, int x, float v) { fn_00a92520(); int* b = (int*)__builtin_alloca(g_01538b14_.m_40 * 4); int n = stub_00a9fa18(b, k, 1); fn_00a91634(); stub_00aa2f84(b, n, x, v); }
// as ._Z10f_00aa3198Pvif 00aa3198
