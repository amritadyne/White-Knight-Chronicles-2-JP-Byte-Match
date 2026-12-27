extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f5dce0> struct Ar_00f5dce0 { T_00f5dce0* d; int n; int cap; T_00f5dce0& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
struct Hk_00f5dce0 { char* d; int n; int cap; void push(char x) { if (n == (cap & 0x3fffffff)) fn_010572f4(this, 1); d[n++] = x; } };
extern "C" void fn_00f5dce0(float f, Hk_00f5dce0* a) { for (int i = 0; i < 4; i++) a->push(0); *(float*)(a->d + a->n - 4) = f; }
// as .fn_00f5dce0 00f5dce0
