extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_002a2718 { virtual ~Bs_002a2718() __asm__("fn_000bf80c"); };
struct M_002a2718 : Bs_002a2718 { virtual ~M_002a2718() { fn_000bf800(this); } char p[268]; };
extern "C" void stub_any();
struct stub_E0_002a2718 { ~stub_E0_002a2718() __asm__("stub_00294508"); char p[5648]; };
__attribute__((noinline)) stub_E0_002a2718::~stub_E0_002a2718() { stub_any(); }
typedef stub_E0_002a2718 E_002a2718;
struct A_002a2718 { ~A_002a2718() __asm__("fn_0028bfb0"); int x; };
struct B_002a2718 { ~B_002a2718() __asm__("fn_00bc6050"); char x[56]; };
struct C_002a2718 { ~C_002a2718() __asm__("fn_004dbb94"); int x; };
typedef E_002a2718 Ar_002a2718[40];
struct D_002a2718 { M_002a2718 m; Ar_002a2718 e; char w[65012]; A_002a2718 a; B_002a2718 b; C_002a2718 c; ~D_002a2718(); };
D_002a2718::~D_002a2718() {}
