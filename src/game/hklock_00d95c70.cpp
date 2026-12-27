extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d95c70> struct Ar_00d95c70 { T_00d95c70* d; int n; int cap; T_00d95c70& operator[](int i) { return d[i]; } };
extern "C" void fn_00c86700(void*, int, int);
template <class T_00d95c70> struct Hk_00d95c70 { T_00d95c70* d; int n; int cap; T_00d95c70& operator[](int i) { return d[i]; } int gc() const { return cap & 0x3fffffff; } void rs(int m) { int c = gc(); if (c < m) fn_00c86700(this, m, sizeof(T_00d95c70)); } void ss(int m) { rs(m); int c = gc(); if (c < m) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T_00d95c70)); } n = m; } };
struct P_00d95c70 { int z[7]; int n; int y[5]; int o; };
struct T_00d95c70 { int z[5]; u8 b; int y[6]; int bits; Hk_00d95c70<P_00d95c70> p; Hk_00d95c70<u16> k; u8 m; };
extern "C" void fn_00da39f8(u32, void*, u32, u16*);
extern "C" void fn_00d95c70(T_00d95c70* t, void* s, int m) { Hk_00d95c70<P_00d95c70>& p = t->p; int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } Hk_00d95c70<u16>& k = t->k; k.ss(o); u32 f = m != 5; int j = 0; for (int i = 0; i < p.n; i++) for (int q = 0; q < p[i].n; q++) { fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j++]); } t->m = m; t->b = 1; }
// as .fn_00d95c70 00d95c70
