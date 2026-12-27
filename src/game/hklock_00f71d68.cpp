extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f71d68> struct Ar_00f71d68 { T_00f71d68* d; int n; int cap; T_00f71d68& operator[](int i) { return d[i]; } };
struct E_00f71d68 { s16 k; s16 z[31]; };
struct T_00f71d68 { int z[2]; Ar_00f71d68<E_00f71d68> a; };
extern "C" E_00f71d68* fn_00f71d68(int k, T_00f71d68* t) { Ar_00f71d68<E_00f71d68>& a = t->a; int n = a.n; for (int i = 0; i < n; i++) { E_00f71d68* e = &a[i]; if (e->k == (s16)k) return e; } return 0; }
// as .fn_00f71d68 00f71d68
