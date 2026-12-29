extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2e380(void*, u32); void fn_00b2dfdc(void*, u32); }
template <int K, int J> struct El_00c828c8 { char c[K]; };
template <class E> struct Pn_00c828c8 { E* p; u32 n; void clr() { if (p) fn_00b2e380(p, n * sizeof(E)); p = 0; n = 0; } ~Pn_00c828c8() { clr(); } };
struct stub_C_00c828c8 { virtual ~stub_C_00c828c8(); int z[5]; };
__attribute__((noinline)) stub_C_00c828c8::~stub_C_00c828c8() { stub_any(); }
struct stub_T_00c828c8 : stub_C_00c828c8 { Pn_00c828c8<El_00c828c8<16, 3> > m0; Pn_00c828c8<El_00c828c8<4, 2> > m1; Pn_00c828c8<El_00c828c8<4, 1> > m2; Pn_00c828c8<El_00c828c8<4, 1> > m3; Pn_00c828c8<El_00c828c8<32, 0> > m4; Pn_00c828c8<El_00c828c8<32, 0> > m5; virtual ~stub_T_00c828c8(); void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, 72); } };
stub_T_00c828c8::~stub_T_00c828c8() {}
// as ._ZN15stub_T_00c828c8D0Ev 00c828c8
