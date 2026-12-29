extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c83e30 { char c[K]; };
template <class E> struct Pn_00c83e30 { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c83e30() { clr(); } };
struct stub_C_00c83e30 { virtual ~stub_C_00c83e30(); int z[5]; };
__attribute__((noinline)) stub_C_00c83e30::~stub_C_00c83e30() { stub_any(); }
struct stub_T_00c83e30 : stub_C_00c83e30 { Pn_00c83e30<El_00c83e30<16, 2> > m0; Pn_00c83e30<El_00c83e30<16, 2> > m1; Pn_00c83e30<El_00c83e30<16, 2> > m2; Pn_00c83e30<El_00c83e30<4, 1> > m3; Pn_00c83e30<El_00c83e30<4, 1> > m4; Pn_00c83e30<El_00c83e30<4, 1> > m5; Pn_00c83e30<El_00c83e30<32, 0> > m6; Pn_00c83e30<El_00c83e30<32, 0> > m7; Pn_00c83e30<El_00c83e30<32, 0> > m8; virtual ~stub_T_00c83e30(); };
stub_T_00c83e30::~stub_T_00c83e30() {}
// as ._ZN15stub_T_00c83e30D1Ev 00c83e30
