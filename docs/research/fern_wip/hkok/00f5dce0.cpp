extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
struct Hk { char* d; int n; int cap; void push(char x) { if (n == (cap & 0x3fffffff)) fn_010572f4(this, 1); d[n++] = x; } };
extern "C" void fn_00f5dce0(float f, Hk* a) { for (int i = 0; i < 4; i++) a->push(0); *(float*)(a->d + a->n - 4) = f; }
// as .fn_00f5dce0 00f5dce0
