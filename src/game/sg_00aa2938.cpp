#include "wkc2.h"
struct Gl_00aa2938 { u32 z[10]; int m_40; }; extern Gl_00aa2938 g_01538b14_;
extern "C" { void fn_00a92520(); void fn_00a91634(); static int __attribute__((noinline)) stub_00a9c218(int*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } int fn_00a9c294(int*, int, int); int fn_00a9c3ac(int); void fn_00a9e26c(int*, int, int, float); static void __attribute__((noinline)) stub_00aa28c4(int*, int, int) { __asm__ volatile ("" : : : "memory"); } void fn_00aa2f84(int*, int, int, float); }
void f_00aa2938(int x) { fn_00a92520(); int* b = (int*)__builtin_alloca(g_01538b14_.m_40 * 4); int n = stub_00a9c218(b, 0); fn_00a91634(); stub_00aa28c4(b, n, x); }
// as ._Z10f_00aa2938i 00aa2938
