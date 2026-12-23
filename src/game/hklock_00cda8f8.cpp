extern "C" void stub_any();
#include "wkc2.h"
template <class T_00cda8f8> struct Ar_00cda8f8 { T_00cda8f8* d; int n; int cap; T_00cda8f8& operator[](int i) { return d[i]; } };
struct E_00cda8f8 { int z[9]; int a, b, c; };
extern "C" void fn_00cda8f8(E_00cda8f8* e, int n) { for (int i = 0; i < n; i++) { int v = e[i].b; e[i].c = v; e[i].b = v; e[i].a = v; } }
// as .fn_00cda8f8 00cda8f8
