#include "wkc2.h"
struct Gl { u32 z[10]; int m_40; int y[163]; int m_696; }; extern Gl g_01538b14_;
struct Sn { char z[60]; char m_60; };
extern "C" { int fn_00a9fa18(int*, void*, int); void fn_00a9db64(void*, int); int fn_00a9c1c4(Sn**); void fn_00aa6dcc(void*, int); void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); int fn_00a9c294(int*, int, int); int fn_00a9c3ac(int); void fn_00a9e26c(int*, int, int, float); void fn_00aa28c4(int*, int, int); void fn_00aa2f84(int*, int, int, float); }
void f(int k) { fn_00a92520(); if (g_01538b14_.m_696 != k) { Sn** b; g_01538b14_.m_696 = k; b = (Sn**)__builtin_alloca(g_01538b14_.m_40 * 4); int n = fn_00a9c1c4(b); for (int i = 0; i < n; i++) fn_00a9db64(b[i], 0); } fn_00a91634(); }
// as ._Z1fi 00a9dd18
