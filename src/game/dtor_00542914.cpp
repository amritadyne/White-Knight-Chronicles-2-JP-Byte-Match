extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_0054256c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00542648(void* p0) { stub_any(); }
struct E_00542914 { char p[16]; ~E_00542914() { stub_00542648(this); } };
struct D_00542914 { char p[24]; E_00542914 e[16]; ~D_00542914(); };
D_00542914::~D_00542914() { stub_0054256c(this); }
// as ._ZN10D_00542914D10E_00542914v 00542914
