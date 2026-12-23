extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Q { int w[11]; u16 h[8]; };
struct T { int z[37]; void* a[13]; int n; };
extern "C" void fn_00cb67b8(void*, int);
extern "C" void fn_00caa7b0(T* t, Q* q) { for (int i = 0; i < t->n; i++) { int c = q->h[i]; q->h[i] = 0; while (c > 0) { c--; fn_00cb67b8(t->a[i], 1); } } }
// as .fn_00caa7b0 00caa7b0
