extern "C" void stub_any();
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
extern "C" void fn_00c86700(void*, int, int);
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } int gc() const { return cap & 0x3fffffff; } void rs(int m) { int c = gc(); if (c < m) fn_00c86700(this, m, sizeof(T)); } void ss(int m) { rs(m); int c = gc(); if (c < m) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; } };
struct P { int z[5]; int n; int y[13]; int o; int x[4]; };
struct T { int z[5]; u8 b; int y[38]; int bits; Hk<P> p; int w[2]; Hk<u16> k; u8 m; };
extern "C" int fn_00da39f8(u32, void*, u32, u16*);
extern "C" int fn_00d820e0(T* t, void* s, int m) { int o = 0; for (int i = 0; i < t->p.n; i++) { t->p.d[i].o = o; o += t->p.d[i].n; } Hk<u16>& k = t->k; k.ss(o); u32 f = m != 5; int r = 0; int j = 0; for (int i = 0; i < t->p.n; i++) { int q; for (q = 0; q < t->p[i].n; q++) { if (fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j + q]) == 1) r = 1; } j += q; } t->m = m; t->b = 1; return r; }
// as .fn_00d820e0 00d820e0
