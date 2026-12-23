extern "C" void stub_any();
extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00cab5f0 { void* f_0; };
extern __thread tlsr_00cab5f0 tls_00bdd1b0_0;
extern __thread int tls_00c924ac_0;
extern "C" { void fn_00c8e590(void*, int, void*, int); void fn_00c8f930(void*, void*, int, int); void fn_00cb6928(void*); }
struct FL_00cab5f0 { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem_00cab5f0 { char w[36]; int lim; FL_00cab5f0 f[16]; void put(void* p, int i, int c) { if (f[i].n < lim) { FL_00cab5f0* q = &f[i]; q->put(p); } else fn_00c8e590(this, i, p, c); } };
extern HkLock g_list;
typedef Section<HkLock, &g_list> Cs;
template <int Z> struct Ar_00cab5f0 { void* d; int n; int cap; ~Ar_00cab5f0() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * Z, 24); } };
struct Ed_00cab5f0 { void* d; int n; int z[3]; ~Ed_00cab5f0() { if (n == 0) return; fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24); } };
struct Q_00cab5f0 { int w[18]; Ed_00cab5f0 e[22]; void operator delete(void* p) { ((Mem_00cab5f0*)tls_00bdd1b0_0.f_0)->put(p, 11, 4); } };
struct It_00cab5f0 { int w; ~It_00cab5f0() { fn_00cb6928(this); } void operator delete(void* p) { ((Mem_00cab5f0*)tls_00bdd1b0_0.f_0)->put(p, 1, 1); } };
struct AA_00cab5f0 { Ar_00cab5f0<4>* d; int n; int cap; ~AA_00cab5f0() { int k = n; for (int i = 0; i < k; i++) d[i].~Ar_00cab5f0(); if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * 12, 24); } };
struct T_00cab5f0 : Cs { Q_00cab5f0* q; int z60[17]; AA_00cab5f0 aa; int z140; u8 own; It_00cab5f0* a[13]; int n200; int z204[124]; Ar_00cab5f0<12> b; ~T_00cab5f0(); };
T_00cab5f0::~T_00cab5f0() { delete q; if (own) { for (int i = 0; i < n200; i++) delete a[i]; } }
// as ._ZN10T_00cab5f0D1Ev 00cab5f0
