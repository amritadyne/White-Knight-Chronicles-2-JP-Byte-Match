extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c83b94 { char c[K]; };
template <class E> struct Pn_00c83b94 { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c83b94() { clr(); } };
struct stub_C_00c83b94 { virtual ~stub_C_00c83b94(); int z[5]; };
__attribute__((noinline)) stub_C_00c83b94::~stub_C_00c83b94() { stub_any(); }
struct stub_T_00c83b94 : stub_C_00c83b94 { Pn_00c83b94<El_00c83b94<16, 3> > m0; Pn_00c83b94<El_00c83b94<4, 2> > m1; Pn_00c83b94<El_00c83b94<4, 1> > m2; Pn_00c83b94<El_00c83b94<4, 1> > m3; Pn_00c83b94<El_00c83b94<32, 0> > m4; Pn_00c83b94<El_00c83b94<32, 0> > m5; virtual ~stub_T_00c83b94(); };
stub_T_00c83b94::~stub_T_00c83b94() {}
// as ._ZN15stub_T_00c83b94D1Ev 00c83b94
