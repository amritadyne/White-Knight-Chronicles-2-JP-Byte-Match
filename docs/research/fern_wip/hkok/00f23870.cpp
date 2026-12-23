extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct X { int z[14]; const char* s; };
struct T { int z[3]; Ar<X*> a; };
extern "C" int fn_00c872e8(const char*, const char*);
extern "C" X* fn_00f23870(T* t, const char* s) { Ar<X*>& a = t->a; for (int i = 0; i < a.n; i++) { const char* q = a[i]->s; if (q && fn_00c872e8(q, s) == 0) return a[i]; } return 0; }
// as .fn_00f23870 00f23870
