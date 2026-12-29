#include "wkc2.h"
extern "C" void* fn_00bc3cc0(unsigned int);
extern "C" static void __attribute__((noinline)) stub_002c1a0c(void* p0) { fn_00bc3cc0(1); __asm__ volatile ("" : : "r"(p0)); }

extern "C" { extern void* g_01357800[]; extern void* g_013577d8[]; extern void* g_01357820[]; void fn_00bc3750(void*); void fn_000f3500(int, void*, unsigned int); }
struct Rd { void* p; ~Rd() { if (p) { fn_00bc3750(p); p = 0; } } };
struct E8 { u32 k; Rd r; ~E8() {} };
struct Rc0 { volatile int n; ~Rc0() {} }; struct CN : Rc0 { E8 e[2]; void dec() { n--; if (n == 0) delete this; } void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
struct GP { CN* p; ~GP() { if (p) { p->n--; if (p->n == 0) delete p; p = 0; } } };
struct XX { virtual void v(); ~XX() {} }; struct X0 : XX { ~X0() {} }; struct X1 : X0 { ~X1() {} }; struct X2 : X0 { ~X2() {} };
struct M0 { char p[580]; ~M0() __asm__("fn_002cc910"); };
struct M1 { char p[44]; ~M1() __asm__("fn_00c183e0"); };
struct M2 { char p[12]; ~M2() __asm__("fn_002d469c"); };
struct M3 { char p[452]; ~M3() __asm__("fn_00bc5a10"); };
struct M4 { char p[8]; ~M4() __asm__("fn_00c18358"); };
struct M5 { char p[52]; ~M5() __asm__("fn_00c182e4"); };
struct M6 { char p[4]; ~M6() __asm__("fn_00c1825c"); };
struct MA { char p[40]; ~MA() { stub_002c1a0c(this); } };
struct MG { MA ma; GP gp; };
struct D_002cbfb8 { char q0[11064]; M0 m0; Rd r1, r2; M1 m1; M2 m2; M3 m3; M4 m4; M5 m5; M6 m6; X0 x0; char q1[2076]; X0 x1; char q2[81948]; X2 x2; char q3[16412]; X0 x3; char q4[16412]; X0 x4; char q5[81948]; X1 x5; char q6[21172]; MA ma; GP gp; ~D_002cbfb8(); };
D_002cbfb8::~D_002cbfb8() { }
