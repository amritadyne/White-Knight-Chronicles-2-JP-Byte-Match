extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct T { int z[16]; Ar<int> a; int y[10]; int end; };
extern "C" int fn_00f830f8(T* t) { Ar<int>& a = t->a; int e = t->end; int m = 0; for (int i = a.n - 1; i >= 0; i--) { int d = e - a[i]; if (d > m) m = d; e = a[i]; } return 144 + ((m + 15) & ~15); }
// as .fn_00f830f8 00f830f8
