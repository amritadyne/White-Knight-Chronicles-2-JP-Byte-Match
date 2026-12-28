// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d820e0> struct Ar_00d820e0 { T_00d820e0* d; int n; int cap; T_00d820e0& operator[](int i) { return d[i]; } };
extern "C" void fn_00c86700(void*, int, int);
template <class T_00d820e0> struct Hk_00d820e0 { T_00d820e0* d; int n; int cap; T_00d820e0& operator[](int i) { return d[i]; } int gc() const { return cap & 0x3fffffff; } void rs(int m) { int c = gc(); if (c < m) fn_00c86700(this, m, sizeof(T_00d820e0)); } void ss(int m) { rs(m); int c = gc(); if (c < m) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T_00d820e0)); } n = m; } };
struct hkB_00d820e0 { char v; hkB_00d820e0() {} hkB_00d820e0(bool b) : v(b) {} operator bool() const { return v != 0; } }; struct P_00d820e0 { int z[5]; int n; int y[13]; int o; int w[4]; }; struct T_00d820e0 { int z[5]; u8 b; int y[38]; int bits; Hk_00d820e0<P_00d820e0> p; int w[2]; Hk_00d820e0<u16> k; u8 m; Hk_00d820e0<P_00d820e0>& gp() { return p; } int gc(int i) { return p[i].n; } int tot() { int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } return o; } };
extern "C" int fn_00da39f8(u32, void*, u32, u16*);
u32 f_00d820e0(T_00d820e0* t, void* s, int m) {  int o = 0; for (int i = 0; i < t->p.n; i++) { t->p.d[i].o = o; o += t->p.d[i].n; } Hk_00d820e0<u16>& k = t->k; k.ss(o); u32 f = m != 5; u32 r = 0; int j = 0; for (int i = 0; i < t->p.n; i++) for (int q = 0; q < t->p[i].n; q++, j++) { if (fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j]) == 1) r = 1; } t->m = m; t->b = 1; return r; }
