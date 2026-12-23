extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E { int z[9]; int a, b, c; };
extern "C" void fn_00cda8f8(E* e, int n) { for (int i = 0; i < n; i++) { int v = e[i].b; e[i].c = v; e[i].b = v; e[i].a = v; } }
// as .fn_00cda8f8 00cda8f8
