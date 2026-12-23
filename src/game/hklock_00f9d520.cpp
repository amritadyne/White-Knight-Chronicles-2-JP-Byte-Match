extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f9d520> struct Ar_00f9d520 { T_00f9d520* d; int n; int cap; T_00f9d520& operator[](int i) { return d[i]; } };
struct T_00f9d520 { Ar_00f9d520<float> a; };
extern "C" int fn_00f9d520(T_00f9d520* t, int n) { int k = 0; for (int i = 0; i < n; i++) { if (t->a[i] != t->a[i + 1]) k++; } return k + 1; }
// as .fn_00f9d520 00f9d520
