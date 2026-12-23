extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T> struct Hk { T* d; int n; u32 cap; T& operator[](int i) { return d[i]; } void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n] = x; n++; } };
template<class T> struct H2 { T* d; int n; u32 cap; void push(const T& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); int k = n; d[k] = x; n = k + 1; } void push2(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = x; } void push3(T x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T)); int k = n; d[k] = x; k++; n = k; } };
extern "C" void fn_00f5d720(int v, Hk<char>* o) { for (int i = 0; i < 2; i++) o->push(0); *(u16*)&o->d[o->n - 2] = v; }
// as .fn_00f5d720 00f5d720
