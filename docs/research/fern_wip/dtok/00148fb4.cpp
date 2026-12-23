extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_001480cc(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00148ed8(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00148070(void* p0) { stub_any(); }
struct E { char p[16]; ~E() { stub_00148070(this); } };
struct D { char p[16]; int m; E e[2]; ~D(); };
D::~D() { if (m) stub_001480cc(this); stub_00148ed8(this); }
// as ._ZN1DD1Ev 00148fb4
