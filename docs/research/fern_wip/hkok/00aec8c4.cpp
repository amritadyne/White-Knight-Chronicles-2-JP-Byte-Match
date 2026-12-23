extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E { int z[9]; };
struct R { int z; char** p; };
struct T { int z[25]; int n; E* a; };
extern void* G;
extern "C" __attribute__((noinline)) int stub_00af4fd4(void*, char*, E*);
extern "C" void fn_00aec8c4(T* t, R** r, u32 n) { void* g = G; for (u32 i = 0; i < n; i++, r++) { char** p = (*r)->p; while (*p) { int k = stub_00af4fd4(g, *p, &t->a[t->n]); t->n += k; p++; } } }
// as .fn_00aec8c4 00aec8c4
