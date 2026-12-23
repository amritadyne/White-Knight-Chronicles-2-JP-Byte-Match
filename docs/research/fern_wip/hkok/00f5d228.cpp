extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T> struct Hk { T* d; int n; u32 cap; T& operator[](int i) { return d[i]; } void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n] = x; n++; } };
extern "C" void fn_00f5d228(int k, Hk<char>* o) { int m = k - 1; while (m & o->n) o->push(0); }
// as .fn_00f5d228 00f5d228
