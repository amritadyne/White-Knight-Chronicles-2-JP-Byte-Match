extern "C" void stub_any();
#include "wkc2.h"
template <class T_00caa7b0> struct Ar_00caa7b0 { T_00caa7b0* d; int n; int cap; T_00caa7b0& operator[](int i) { return d[i]; } };
struct Q_00caa7b0 { int w[11]; u16 h[8]; };
struct T_00caa7b0 { int z[37]; void* a[13]; int n; };
extern "C" void fn_00cb67b8(void*, int);
extern "C" void fn_00caa7b0(T_00caa7b0* t, Q_00caa7b0* q) { for (int i = 0; i < t->n; i++) { int c = q->h[i]; q->h[i] = 0; while (c > 0) { c--; fn_00cb67b8(t->a[i], 1); } } }
// as .fn_00caa7b0 00caa7b0
