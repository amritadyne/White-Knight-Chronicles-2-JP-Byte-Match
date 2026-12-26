#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_009aa998(void*);
extern "C" void fn_009aa978(void*);
extern "C" void __attribute__((noinline)) stub_0099cd4c(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0099cea4(void* p) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_0099d3a4(void* p) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_0099f664(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0099d3cc(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0099cebc(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_0099ede4(void* p) { stub_any(); }
struct M1_009a0994 { int a[4]; M1_009a0994() { stub_0099cd4c(this); } ~M1_009a0994() { stub_0099ede4(this); } };
struct M2_009a0994 { int a[3]; M2_009a0994() { stub_0099cea4(this); } ~M2_009a0994() { stub_0099cebc(this); } };
struct M3_009a0994 { int a[4]; M3_009a0994() { stub_0099d3a4(this); } ~M3_009a0994() { stub_0099d3cc(this); } };
struct M4_009a0994 { int a[4]; M4_009a0994() { fn_009aa978(this); } ~M4_009a0994() { fn_009aa998(this); } };
struct D_009a0994 { int a[2]; M1_009a0994 m1; M2_009a0994 m2; M3_009a0994 m3; M4_009a0994 m4; D_009a0994(); };
D_009a0994::D_009a0994() { stub_0099f664(this); }
