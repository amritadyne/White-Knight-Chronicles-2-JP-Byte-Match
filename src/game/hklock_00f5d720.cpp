extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f5d720> struct Ar_00f5d720 { T_00f5d720* d; int n; int cap; T_00f5d720& operator[](int i) { return d[i]; } };
extern "C" void fn_010572f4(void*, int);
template<class T_00f5d720> struct Hk_00f5d720 { T_00f5d720* d; int n; u32 cap; T_00f5d720& operator[](int i) { return d[i]; } void push(const T_00f5d720& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d720)); d[n++] = x; } void push2(T_00f5d720 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d720)); d[n] = x; n++; } };
template<class T_00f5d720> struct H2_00f5d720 { T_00f5d720* d; int n; u32 cap; void push(const T_00f5d720& x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d720)); int k = n; d[k] = x; n = k + 1; } void push2(T_00f5d720 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d720)); d[n++] = x; } void push3(T_00f5d720 x) { if (n == (int)(cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00f5d720)); int k = n; d[k] = x; k++; n = k; } };
extern "C" void fn_00f5d720(int v, Hk_00f5d720<char>* o) { for (int i = 0; i < 2; i++) o->push(0); *(u16*)&o->d[o->n - 2] = v; }
// as .fn_00f5d720 00f5d720
