extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f9aa40> struct Ar_00f9aa40 { T_00f9aa40* d; int n; int cap; T_00f9aa40& operator[](int i) { return d[i]; } };
extern "C" void fn_00f9aa40(float* a, u32 n) { float s = a[0]; for (u32 i = 1; i < n; i++) { s += a[i]; a[i] = s; } }
// as .fn_00f9aa40 00f9aa40
