#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_009aaa58(void*);
extern "C" void fn_009aaa64(void*);
extern "C" void fn_00bcd410(void*);
extern "C" void fn_00bcd400(void*);
extern "C" void __attribute__((noinline)) stub_009a6dec(void* p) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_009a62a4(void* p) { stub_any(); }
extern "C" void __attribute__((noinline)) stub_009a5fb0(void* p) { stub_any(); }
struct Eb_009a6f44 { int a[18]; Eb_009a6f44() { stub_009a6dec(this); } void rel() { stub_009a5fb0(this); } ~Eb_009a6f44() { rel(); } };
struct E_009a6f44 : Eb_009a6f44 {  };
struct M1 { int a; M1() { fn_009aaa58(this); } ~M1() { fn_009aaa64(this); } };
struct M2 { int a[41]; int f164, f168; M2() { fn_00bcd410(this); } ~M2() { fn_00bcd400(this); } };
struct Arr_009a6f44 { E_009a6f44 e[256]; };
struct D_009a6f44 : Arr_009a6f44 {  char q[2224]; M1 m1; M2 m2; D_009a6f44(); };
D_009a6f44::D_009a6f44() { m2.f168 = 0; m2.f164 = 0; stub_009a62a4(this); }
