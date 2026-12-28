extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_00220b28 { Bs_00220b28() __asm__("fn_000bf7c0"); virtual ~Bs_00220b28() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_00220b28 : Bs_00220b28 { char p[260]; void* o; M_00220b28(void* q) { o = q; } virtual ~M_00220b28() { fin(); } };
struct C_00220b28 { C_00220b28() __asm__("fn_000330c0"); int x; };
struct K_00220b28 { u8 a; char w[31]; float c; u8 d, e; K_00220b28() { a = 0; c = 500.0f; d = 0; e = 0; } };
struct D_00220b28 { virtual void f(); int v; M_00220b28 m; char q[72]; K_00220b28 k; char z[124172]; C_00220b28 cc; D_00220b28(); };
D_00220b28::D_00220b28() : m(this) {}
// as ._ZN10D_00220b28C1Ev 00220b28
