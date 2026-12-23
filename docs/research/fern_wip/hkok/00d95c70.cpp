extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_00c86700(void*, int, int);
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } int gc() const { return cap & 0x3fffffff; } void rs(int m) { int c = gc(); if (c < m) fn_00c86700(this, m, sizeof(T)); } void ss(int m) { rs(m); int c = gc(); if (c < m) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } };
struct P { int z[7]; int n; int y[5]; int o; };
struct T { int z[5]; u8 b; int y[6]; int bits; Hk<P> p; Hk<u16> k; u8 m; };
extern "C" void fn_00da39f8(u32, void*, u32, u16*);
extern "C" void fn_00d95c70(T* t, void* s, int m) { Hk<P>& p = t->p; int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } Hk<u16>& k = t->k; k.ss(o); u32 f = m != 5; int j = 0; for (int i = 0; i < p.n; i++) for (int q = 0; q < p[i].n; q++) { fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j++]); } t->m = m; t->b = 1; }
// as .fn_00d95c70 00d95c70
