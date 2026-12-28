extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_000bf800(void*);
struct Bs_00220a40 { Bs_00220a40() __asm__("fn_000bf7c0"); virtual ~Bs_00220a40() __asm__("fn_000bf80c"); int x; void fin() { fn_000bf800(this); } };
struct M_00220a40 : Bs_00220a40 { char p[260]; void* o; M_00220a40(void* q) { o = q; } virtual ~M_00220a40() { fin(); } };
struct C_00220a40 { C_00220a40() __asm__("fn_000330c0"); int x; };
struct K_00220a40 { u8 a; char w[31]; float c; u8 d, e; K_00220a40() { a = 0; c = 500.0f; d = 0; e = 0; } };
struct D_00220a40 { virtual void f(); int v; M_00220a40 m; char q[72]; K_00220a40 k; char z[124172]; C_00220a40 cc; D_00220a40(); };
D_00220a40::D_00220a40() : m(this) {}
// as ._ZN10D_00220a40C1Ev 00220a40
