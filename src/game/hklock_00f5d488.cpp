extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f5d488> struct Ar_00f5d488 { T_00f5d488* d; int n; int cap; T_00f5d488& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00f5d488> struct Hk_00f5d488 { T_00f5d488* d; int n; u32 cap; T_00f5d488& operator[](int i) { return d[i]; } void push(const T_00f5d488& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d488)); d[n++] = x; } void push2(T_00f5d488 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d488)); d[n] = x; n++; } };
extern "C" void fn_00f5d488(int k, Hk_00f5d488<char>* o) { for (int i = 0; i < k; i++) o->push(0); }
// as .fn_00f5d488 00f5d488
