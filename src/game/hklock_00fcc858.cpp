extern "C" void stub_any();
#include "wkc2.h"
template <class T_00fcc858> struct Ar_00fcc858 { T_00fcc858* d; int n; int cap; T_00fcc858& operator[](int i) { return d[i]; } };
struct T_00fcc858 { Ar_00fcc858<int>* a; };
extern "C" int fn_00fcc858(T_00fcc858* t, int i) { int r = i; while ((*t->a)[r] >= 0) r = (*t->a)[r]; int l = r; while ((*t->a)[i] >= 0) { int n = (*t->a)[i]; (*t->a)[i] = l; i = n; } return i; }
// as .fn_00fcc858 00fcc858
