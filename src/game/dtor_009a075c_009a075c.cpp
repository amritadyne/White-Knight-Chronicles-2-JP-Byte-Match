#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_009aa998(void*);
extern "C" void __attribute__((noinline)) stub_0099f4d0(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0099d3cc(void* p) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_0099cebc(void* p) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_0099ede4(void* p) { stub_any(); }
struct M1_009a075c { int a[4]; ~M1_009a075c() { stub_0099ede4(this); } };
struct M2_009a075c { int a[3]; ~M2_009a075c() { stub_0099cebc(this); } };
struct M3_009a075c { int a[4]; ~M3_009a075c() { stub_0099d3cc(this); } };
struct M4_009a075c { int a[4]; ~M4_009a075c() { fn_009aa998(this); } };
struct D_009a075c { int a[2]; M1_009a075c m1; M2_009a075c m2; M3_009a075c m3; M4_009a075c m4; ~D_009a075c(); };
D_009a075c::~D_009a075c() { stub_0099f4d0(this); }
