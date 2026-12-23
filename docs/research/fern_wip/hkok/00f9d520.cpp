extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct T { Ar<float> a; };
extern "C" int fn_00f9d520(T* t, int n) { int k = 0; for (int i = 0; i < n; i++) { if (t->a[i] != t->a[i + 1]) k++; } return k + 1; }
// as .fn_00f9d520 00f9d520
