extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b84b24> struct Ar_00b84b24 { T_00b84b24* d; int n; int cap; T_00b84b24& operator[](int i) { return d[i]; } };
struct E_00b84b24 { int z[20]; int m[7]; int k[8]; int a; int n; int b; };
struct T_00b84b24 { int h; struct { E_00b84b24 e; } e[1]; };
struct GG_00b84b24 { int z[2]; int b; E_00b84b24* e; int a; };
struct GP_00b84b24 { int* q; int b; void* e; int a; int b2; };
extern GG_00b84b24 G; extern void (*tab[])();
extern "C" void fn_00bc80a0(void*, int, int);
extern "C" void fn_00b84b24(T_00b84b24* t, int i) { E_00b84b24* e = &t->e[i].e; int a = e->a, b = e->b; u32 n = e->n; G.e = e; G.a = a; G.b = b; for (u32 j = 1; j < n; j++, n = e->n) tab[e->k[j]](); e->n = 1; fn_00bc80a0(e->m, 255, 28); }
// as .fn_00b84b24 00b84b24
