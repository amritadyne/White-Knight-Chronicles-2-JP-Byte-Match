extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c823bc { char c[K]; };
template <class E> struct Pn_00c823bc { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c823bc() { clr(); } };
struct stub_C_00c823bc { virtual ~stub_C_00c823bc(); int z[6]; };
__attribute__((noinline)) stub_C_00c823bc::~stub_C_00c823bc() { stub_any(); }
struct stub_T_00c823bc : stub_C_00c823bc { Pn_00c823bc<El_00c823bc<16, 3> > m0; Pn_00c823bc<El_00c823bc<16, 3> > m1; Pn_00c823bc<El_00c823bc<16, 2> > m2; Pn_00c823bc<El_00c823bc<4, 1> > m3; Pn_00c823bc<El_00c823bc<4, 1> > m4; Pn_00c823bc<El_00c823bc<4, 1> > m5; Pn_00c823bc<El_00c823bc<4, 1> > m6; Pn_00c823bc<El_00c823bc<4, 1> > m7; Pn_00c823bc<El_00c823bc<32, 0> > m8; Pn_00c823bc<El_00c823bc<32, 0> > m9; Pn_00c823bc<El_00c823bc<32, 0> > m10; Pn_00c823bc<El_00c823bc<32, 0> > m11; virtual ~stub_T_00c823bc(); };
stub_T_00c823bc::~stub_T_00c823bc() {}
// as ._ZN15stub_T_00c823bcD1Ev 00c823bc
