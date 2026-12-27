#include "wkc2.h"
struct Gl_00a9dd18 { u32 z[10]; int m_40; int y[163]; int m_696; }; extern Gl_00a9dd18 g_01538b14_;
struct Sn_00a9dd18 { char z[60]; char m_60; };
extern "C" { int fn_00a9fa18(int*, void*, int); static void __attribute__((noinline)) stub_00a9db64(void*, int) { __asm__ volatile ("" : : : "memory"); } static int __attribute__((noinline)) stub_00a9c1c4(Sn_00a9dd18**) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa6dcc(void*, int); void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); int fn_00a9c294(int*, int, int); int fn_00a9c3ac(int); void fn_00a9e26c(int*, int, int, float); void fn_00aa28c4(int*, int, int); void fn_00aa2f84(int*, int, int, float); }
void f_00a9dd18(int k) { fn_00a92520(); if (g_01538b14_.m_696 != k) { Sn_00a9dd18** b; g_01538b14_.m_696 = k; b = (Sn_00a9dd18**)__builtin_alloca(g_01538b14_.m_40 * 4); int n = stub_00a9c1c4(b); for (int i = 0; i < n; i++) stub_00a9db64(b[i], 0); } fn_00a91634(); }
// as ._Z10f_00a9dd18i 00a9dd18
