extern "C" void stub_any();
#include "wkc2.h"
template <class T_00fcd290> struct Ar_00fcd290 { T_00fcd290* d; int n; int cap; T_00fcd290& operator[](int i) { return d[i]; } };
extern "C" { void fn_010571c4(void*, int, int); void fn_010572f4(void*, int); }
template<class T_00fcd290> struct Hk_00fcd290 { T_00fcd290* d; int n; int cap; T_00fcd290& operator[](int i) { return d[i]; }  void push(const T_00fcd290& x) { if (n == (cap & 0x3fffffff)) fn_010572f4(this, sizeof(T_00fcd290)); d[n++] = x; } };
struct T_00fcd290 { Hk_00fcd290<int>* a; int n; };
extern "C" void fn_00fcd290(T_00fcd290* t, Hk_00fcd290<int>* o) { int* e = (*t->a).d + t->n; for (int* p = (*t->a).d; p != e; p++) { if (*p >= 0) { int r; while ((r = (*t->a)[*p]) >= 0) *p = r; } } int c = 0; for (int i = 0; i < t->n; i++) { int v = (*t->a)[i]; if (v < 0) { o->push(-v); (*t->a)[i] = c; c++; } else (*t->a)[i] = (*t->a)[v]; } }
// as .fn_00fcd290 00fcd290
