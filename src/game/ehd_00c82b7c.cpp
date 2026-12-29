extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c82b7c { char c[K]; };
template <class E> struct Pn_00c82b7c { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c82b7c() { clr(); } };
struct stub_C_00c82b7c { virtual ~stub_C_00c82b7c(); int z[5]; };
__attribute__((noinline)) stub_C_00c82b7c::~stub_C_00c82b7c() { stub_any(); }
struct stub_T_00c82b7c : stub_C_00c82b7c { Pn_00c82b7c<El_00c82b7c<16, 2> > m0; Pn_00c82b7c<El_00c82b7c<16, 2> > m1; Pn_00c82b7c<El_00c82b7c<16, 2> > m2; Pn_00c82b7c<El_00c82b7c<4, 1> > m3; Pn_00c82b7c<El_00c82b7c<4, 1> > m4; Pn_00c82b7c<El_00c82b7c<4, 1> > m5; Pn_00c82b7c<El_00c82b7c<32, 0> > m6; Pn_00c82b7c<El_00c82b7c<32, 0> > m7; Pn_00c82b7c<El_00c82b7c<32, 0> > m8; virtual ~stub_T_00c82b7c(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 96); } };
stub_T_00c82b7c::~stub_T_00c82b7c() {}
// as ._ZN15stub_T_00c82b7cD0Ev 00c82b7c
