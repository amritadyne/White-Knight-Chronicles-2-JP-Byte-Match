extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f5d228> struct Ar_00f5d228 { T_00f5d228* d; int n; int cap; T_00f5d228& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00f5d228> struct Hk_00f5d228 { T_00f5d228* d; int n; u32 cap; T_00f5d228& operator[](int i) { return d[i]; } void push(const T_00f5d228& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d228)); d[n++] = x; } void push2(T_00f5d228 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d228)); d[n] = x; n++; } };
extern "C" void fn_00f5d228(int k, Hk_00f5d228<char>* o) { int m = k - 1; while (m & o->n) o->push(0); }
// as .fn_00f5d228 00f5d228
