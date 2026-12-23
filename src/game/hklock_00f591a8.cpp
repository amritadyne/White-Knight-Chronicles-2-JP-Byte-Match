extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f591a8> struct Ar_00f591a8 { T_00f591a8* d; int n; int cap; T_00f591a8& operator[](int i) { return d[i]; } };
struct O_00f591a8 { int z[11]; void* w; };
struct E_00f591a8 { O_00f591a8* o; int z[23]; };
struct T_00f591a8 { int z[3]; void* w; Ar_00f591a8<E_00f591a8> a; void f(void* p); };
void T_00f591a8::f(void* p) { w = p; Ar_00f591a8<E_00f591a8>& r = a; int n = r.n; for (int i = 0; i < n; i++) { O_00f591a8* o = r[i].o; if (o) o->w = p; } }
// as ._ZN10T_00f591a81fEPv 00f591a8
