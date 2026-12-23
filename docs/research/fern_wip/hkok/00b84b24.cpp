extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct E { int z[20]; int m[7]; int k[8]; int a; int n; int b; };
struct T { int h; struct { E e; } e[1]; };
struct GG { int z[2]; int b; E* e; int a; };
struct GP { int* q; int b; void* e; int a; int b2; };
extern GG G; extern void (*tab[])();
extern "C" void fn_00bc80a0(void*, int, int);
extern "C" void fn_00b84b24(T* t, int i) { E* e = &t->e[i].e; int a = e->a, b = e->b; u32 n = e->n; G.e = e; G.a = a; G.b = b; for (u32 j = 1; j < n; j++, n = e->n) tab[e->k[j]](); e->n = 1; fn_00bc80a0(e->m, 255, 28); }
// as .fn_00b84b24 00b84b24
