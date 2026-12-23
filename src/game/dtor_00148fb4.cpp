extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_001480cc(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00148ed8(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00148070(void* p0) { stub_any(); }
struct E_00148fb4 { char p[16]; ~E_00148fb4() { stub_00148070(this); } };
struct D_00148fb4 { char p[16]; int m; E_00148fb4 e[2]; ~D_00148fb4(); };
D_00148fb4::~D_00148fb4() { if (m) stub_001480cc(this); stub_00148ed8(this); }
// as ._ZN10D_00148fb4D10E_00148fb4v 00148fb4
