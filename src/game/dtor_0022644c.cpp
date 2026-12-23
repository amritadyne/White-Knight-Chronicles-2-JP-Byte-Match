#include "wkc2_ref.h"

struct Rt_0022644c { virtual ~Rt_0022644c() __asm__("fn_00032ff0"); };
struct P1_0022644c { int x; ~P1_0022644c() __asm__("fn_00bf4518"); };
struct P2_0022644c { int x; ~P2_0022644c() __asm__("fn_00bf44cc"); };
struct P3_0022644c { int x; ~P3_0022644c() __asm__("fn_00bf4480"); };
struct D_0022644c : Rt_0022644c { char p[14]; u16 o1, o2, n1, o3, o4, n2, o5, o6, n3; virtual ~D_0022644c(); };
D_0022644c::~D_0022644c() { { P1_0022644c* p = (P1_0022644c*)((char*)this + o1); P1_0022644c* q = p; for (u32 i = 0; i < n1; i++, q++) q->~P1_0022644c(); } { P2_0022644c* p = (P2_0022644c*)((char*)this + o3); P2_0022644c* q = p; for (u32 i = 0; i < n2; i++, q++) q->~P2_0022644c(); } { P3_0022644c* p = (P3_0022644c*)((char*)this + o5); P3_0022644c* q = p; for (u32 i = 0; i < n3; i++, q++) q->~P3_0022644c(); } }
// as ._ZN10D_0022644cD0Ev 0022644c
