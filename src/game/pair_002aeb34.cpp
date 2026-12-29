#include "wkc2.h"
 typedef __vector float vf4; extern "C" void fn_00bc3740(void*);
struct Rb { void* p; Rb() : p(0) {} void rel() { if (p) { fn_00bc3740(p); p = 0; } } void set(void* q) { rel(); p = q; } ~Rb() { if (p) { fn_00bc3740(p); p = 0; } } }; struct Rc : Rb {};
struct V2 { u32 a, b; V2() : a(0), b(0) {} };
static inline vf4 vsplat(float x) { return (vf4){x, x, x, x}; }
extern "C" void em(void*); extern "C" void __attribute__((noinline)) stub_002a97d4(void* p) { __asm__ __volatile__("nop"); __asm__ __volatile__("nop"); }
extern "C" void __attribute__((noinline)) stub_002ac090(void* p) { em(p); em(p); }
struct X { char p[32]; X() { stub_002a97d4(this); } };
struct E { char p[20]; V2 a, b, c, d; V2 v[9]; u8 b124; char q[3]; X x; char q2[152]; Rc r1; Rc r2; E() : b124(0) { stub_002ac090(this); } void clr() { stub_002ac090(this); } };
struct D_002aeb34 { char q[992]; vf4 v; u32 k1008, k1012; float k1016; u32 k1020; u8 b1024; char q2[7]; E e[2]; char q3[152]; X x; Rc r1856; D_002aeb34(); void set(int n) { k1016 = n; } };
D_002aeb34::D_002aeb34() : v(vsplat(1.0f)), k1008(0), k1012(10), k1020(0), b1024(0) { k1016 = 0; for (int i = 0; i < 2; i++) e[i].clr(); }
