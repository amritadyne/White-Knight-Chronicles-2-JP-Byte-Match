#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_009608bc(void* p) { stub_any(); }
struct E { int a; u32 h : 4, l : 28; void c() { a = 0; h = 0; } E() { c(); } ~E() { c(); } }; struct D_00960a24 { int n; int g[3]; E e[31]; D_00960a24(); };
D_00960a24::D_00960a24() : n(0) { n = 0; stub_009608bc(this); }
