#include "wkc2_ref.h"

struct Rt { virtual ~Rt() __asm__("fn_00032ff0"); };
struct P1 { int x; ~P1() __asm__("fn_00bf4518"); };
struct P2 { int x; ~P2() __asm__("fn_00bf44cc"); };
struct P3 { int x; ~P3() __asm__("fn_00bf4480"); };
struct D : Rt { char p[14]; u16 o1, o2, n1, o3, o4, n2, o5, o6, n3; virtual ~D(); };
D::~D() { { P1* p = (P1*)((char*)this + o1); P1* q = p; for (u32 i = 0; i < n1; i++, q++) q->~P1(); } { P2* p = (P2*)((char*)this + o3); P2* q = p; for (u32 i = 0; i < n2; i++, q++) q->~P2(); } { P3* p = (P3*)((char*)this + o5); P3* q = p; for (u32 i = 0; i < n3; i++, q++) q->~P3(); } }
// as ._ZN1DD1Ev 0022659c
