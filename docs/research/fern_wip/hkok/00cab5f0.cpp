extern "C" void stub_any();
extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0;
extern __thread int tls_00c924ac_0;
extern "C" { void fn_00c8e590(void*, int, void*, int); void fn_00c8f930(void*, void*, int, int); void fn_00cb6928(void*); }
struct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem { char w[36]; int lim; FL f[16]; void put(void* p, int i, int c) { if (f[i].n < lim) { FL* q = &f[i]; q->put(p); } else fn_00c8e590(this, i, p, c); } };
extern HkLock g_list;
typedef Section<HkLock, &g_list> Cs;
template <int Z> struct Ar { void* d; int n; int cap; ~Ar() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * Z, 24); } };
struct Ed { void* d; int n; int z[3]; ~Ed() { if (n == 0) return; fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24); } };
struct Q { int w[18]; Ed e[22]; void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put(p, 11, 4); } };
struct It { int w; ~It() { fn_00cb6928(this); } void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put(p, 1, 1); } };
struct AA { Ar<4>* d; int n; int cap; ~AA() { int k = n; for (int i = 0; i < k; i++) d[i].~Ar(); if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 12, 24); } };
struct T : Cs { Q* q; int z60[17]; AA aa; int z140; u8 own; It* a[13]; int n200; int z204[124]; Ar<12> b; ~T(); };
T::~T() { delete q; if (own) { for (int i = 0; i < n200; i++) delete a[i]; } }
// as ._ZN1TD1Ev 00cab5f0
