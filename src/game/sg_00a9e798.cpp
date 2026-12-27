#include "wkc2.h"
struct Gl_00a9e798 { u32 z[10]; int m_40; }; extern Gl_00a9e798 g_01538b14_;
extern "C" { void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); static int __attribute__((noinline)) stub_00a9c294(int*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } static int __attribute__((noinline)) stub_00a9c3ac(int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } static void __attribute__((noinline)) stub_00a9e26c(int*, int, int, float) { __asm__ volatile ("" : : : "memory"); } void fn_00aa28c4(int*, int, int); void fn_00aa2f84(int*, int, int, float); }
void f_00a9e798(int k, int x, float v) { fn_00a92520(); int* b = (int*)__builtin_alloca(g_01538b14_.m_40 * 4); int n = stub_00a9c294(b, k, 0); fn_00a91634(); int q = -128; if (x > -129) { q = x; if (x > 128) q = 128; } stub_00a9e26c(b, n, stub_00a9c3ac(q), v); }
// as ._Z10f_00a9e798iif 00a9e798
