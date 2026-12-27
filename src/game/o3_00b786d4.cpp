extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b786d4> struct Ar_00b786d4 { T_00b786d4* d; int n; int cap; T_00b786d4& operator[](int i) { return d[i]; } };
struct E_00b786d4 { u8 k; u8 z[7]; };
struct T_00b786d4 { int z; u8 n; u8 y[30]; E_00b786d4 e[1]; };
extern "C" int fn_00b786d4(T_00b786d4* t, u8 k) { u32 n = t->n; for (u32 i = 0; i < n; i++) { if (t->e[i].k == (u8)k) return 1; } return 0; }
// as .fn_00b786d4 00b786d4
