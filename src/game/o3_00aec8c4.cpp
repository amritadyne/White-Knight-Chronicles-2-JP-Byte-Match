extern "C" void stub_any();
#include "wkc2.h"
template <class T_00aec8c4> struct Ar_00aec8c4 { T_00aec8c4* d; int n; int cap; T_00aec8c4& operator[](int i) { return d[i]; } };
struct E_00aec8c4 { int z[9]; };
struct R_00aec8c4 { int z; char** p; };
struct T_00aec8c4 { int z[25]; int n; E_00aec8c4* a; };
extern void* G;
extern "C" __attribute__((noinline)) int stub_00af4fd4(void*, char*, E_00aec8c4*);
extern "C" void fn_00aec8c4(T_00aec8c4* t, R_00aec8c4** r, u32 n) { void* g = G; for (u32 i = 0; i < n; i++, r++) { char** p = (*r)->p; while (*p) { int k = stub_00af4fd4(g, *p, &t->a[t->n]); t->n += k; p++; } } }
// as .fn_00aec8c4 00aec8c4
