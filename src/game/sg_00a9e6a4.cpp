#include "wkc2.h"
struct Gl_00a9e6a4 { u32 z[10]; int m_40; }; extern Gl_00a9e6a4 g_01538b14_;
extern "C" { int fn_00a9c320(int*, int, int); int fn_00a9fa18(int*, void*, int); void fn_00a9db64(void*, int); int fn_00a9c1c4(void*); void fn_00aa6dcc(void*, int); void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); static int __attribute__((noinline)) stub_00a9c294(int*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } int fn_00a9c3ac(int); static void __attribute__((noinline)) stub_00a9e26c(int*, int, int, float) { __asm__ volatile ("" : : : "memory"); } void fn_00aa28c4(int*, int, int); void fn_00aa2f84(int*, int, int, float); }
void f_00a9e6a4(int k, float x, float y) { fn_00a92520(); int* b = (int*)__builtin_alloca(g_01538b14_.m_40 * 4); int n = stub_00a9c294(b, k, 0); fn_00a91634(); int v; if (!(x < 1.0f)) v = 4096; else if (x < -1.0f) v = -4096; else v = (int)(x * 4096.0f); stub_00a9e26c(b, n, v, y); }
// as ._Z10f_00a9e6a4iff 00a9e6a4
