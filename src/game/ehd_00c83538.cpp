extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c83538 { char c[K]; };
template <class E> struct Pn_00c83538 { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c83538() { clr(); } };
struct stub_C_00c83538 { virtual ~stub_C_00c83538(); int z[5]; };
__attribute__((noinline)) stub_C_00c83538::~stub_C_00c83538() { stub_any(); }
struct stub_T_00c83538 : stub_C_00c83538 { Pn_00c83538<El_00c83538<16, 4> > m0; Pn_00c83538<El_00c83538<16, 4> > m1; Pn_00c83538<El_00c83538<16, 3> > m2; Pn_00c83538<El_00c83538<4, 2> > m3; Pn_00c83538<El_00c83538<4, 2> > m4; Pn_00c83538<El_00c83538<4, 1> > m5; Pn_00c83538<El_00c83538<4, 1> > m6; Pn_00c83538<El_00c83538<4, 1> > m7; Pn_00c83538<El_00c83538<4, 1> > m8; Pn_00c83538<El_00c83538<4, 1> > m9; Pn_00c83538<El_00c83538<32, 0> > m10; Pn_00c83538<El_00c83538<32, 0> > m11; Pn_00c83538<El_00c83538<32, 0> > m12; Pn_00c83538<El_00c83538<32, 0> > m13; Pn_00c83538<El_00c83538<32, 0> > m14; virtual ~stub_T_00c83538(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 144); } };
stub_T_00c83538::~stub_T_00c83538() {}
// as ._ZN15stub_T_00c83538D0Ev 00c83538
