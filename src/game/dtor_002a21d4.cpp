extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_002a21d4 { virtual ~Bs_002a21d4() __asm__("fn_000bf80c"); };
struct M_002a21d4 : Bs_002a21d4 { virtual ~M_002a21d4() { fn_000bf800(this); } char p[268]; };
extern "C" void stub_any();
struct stub_E0_002a21d4 { ~stub_E0_002a21d4() __asm__("stub_00294508"); char p[5648]; };
__attribute__((noinline)) stub_E0_002a21d4::~stub_E0_002a21d4() { stub_any(); }
struct E_002a21d4 : stub_E0_002a21d4 {};
struct A_002a21d4 { ~A_002a21d4() __asm__("fn_0028bfb0"); int x; };
struct B_002a21d4 { ~B_002a21d4() __asm__("fn_00bc6050"); char x[56]; };
struct C_002a21d4 { ~C_002a21d4() __asm__("fn_004dbb94"); int x; };
struct Ar_002a21d4 { E_002a21d4 e[40]; };
struct D_002a21d4 { M_002a21d4 m; Ar_002a21d4 e; char w[65012]; A_002a21d4 a; B_002a21d4 b; C_002a21d4 c; ~D_002a21d4(); };
D_002a21d4::~D_002a21d4() {}
// as ._ZN10D_002a21d4D1Ev 002a21d4
