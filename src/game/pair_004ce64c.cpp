#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_004ce2c8(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct V { int a, b; }; struct E { char p[112]; float f; char q[96]; }; struct T { E e[15]; char r[64]; u16 n; }; struct G { int z; T* t; }; extern G g_004ce64c_0; extern "C" float fn_00041b94(void*);
extern "C" int fn_004ce64c(V* a, int n) { stub_004ce2c8(a, n); T* t = g_004ce64c_0.t; int i = t->n; t->e[i - 1].f = fn_00041b94(&a[n - 1]); return 1; }
