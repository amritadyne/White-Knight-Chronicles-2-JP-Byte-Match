extern "C" void stub_any();
#include "wkc2.h"
template <class T_00f23870> struct Ar_00f23870 { T_00f23870* d; int n; int cap; T_00f23870& operator[](int i) { return d[i]; } };
struct X_00f23870 { int z[14]; const char* s; };
struct T_00f23870 { int z[3]; Ar_00f23870<X_00f23870*> a; };
extern "C" int fn_00c872e8(const char*, const char*);
extern "C" X_00f23870* fn_00f23870(T_00f23870* t, const char* s) { Ar_00f23870<X_00f23870*>& a = t->a; for (int i = 0; i < a.n; i++) { const char* q = a[i]->s; if (q && fn_00c872e8(q, s) == 0) return a[i]; } return 0; }
// as .fn_00f23870 00f23870
