extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c82f68 { char c[K]; };
template <class E> struct Pn_00c82f68 { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c82f68() { clr(); } };
struct stub_C_00c82f68 { virtual ~stub_C_00c82f68(); int z[6]; };
__attribute__((noinline)) stub_C_00c82f68::~stub_C_00c82f68() { stub_any(); }
struct stub_T_00c82f68 : stub_C_00c82f68 { Pn_00c82f68<El_00c82f68<16, 3> > m0; Pn_00c82f68<El_00c82f68<16, 3> > m1; Pn_00c82f68<El_00c82f68<16, 2> > m2; Pn_00c82f68<El_00c82f68<4, 1> > m3; Pn_00c82f68<El_00c82f68<4, 1> > m4; Pn_00c82f68<El_00c82f68<4, 1> > m5; Pn_00c82f68<El_00c82f68<4, 1> > m6; Pn_00c82f68<El_00c82f68<4, 1> > m7; Pn_00c82f68<El_00c82f68<32, 0> > m8; Pn_00c82f68<El_00c82f68<32, 0> > m9; Pn_00c82f68<El_00c82f68<32, 0> > m10; Pn_00c82f68<El_00c82f68<32, 0> > m11; virtual ~stub_T_00c82f68(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 192); } };
stub_T_00c82f68::~stub_T_00c82f68() {}
// as ._ZN15stub_T_00c82f68D0Ev 00c82f68
