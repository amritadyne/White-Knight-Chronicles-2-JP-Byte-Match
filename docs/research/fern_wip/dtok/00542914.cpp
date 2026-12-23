extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void __attribute__((noinline)) stub_0054256c(void* p0) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_00542648(void* p0) { stub_any(); }
struct E { char p[16]; ~E() { stub_00542648(this); } };
struct D { char p[24]; E e[16]; ~D(); };
D::~D() { stub_0054256c(this); }
// as ._ZN1DD1Ev 00542914
