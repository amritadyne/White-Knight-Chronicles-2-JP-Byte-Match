#include "wkc2.h"
typedef vector float vf;
struct V_00b0d338 { vf a, b; V_00b0d338() { a = (vf){0,0,0,0}; b = (vf){0,0,0,0}; } };
struct Rb_00b0d338 { u8 rc; Rb_00b0d338() __asm__("fn_00b2dde8"); virtual void v0(); };
struct Pr_00b0d338 { u32 a, b; Pr_00b0d338() { b = 0; a = 0; } };
struct Pq_00b0d338 { char* a; u32 b; Pq_00b0d338() { b = 0; a = 0; } };
struct Tr_00b0d338 { u32 a, b; void* c; Tr_00b0d338() { a = 0; b = 0; c = 0; } };
struct Ro_00b0d338 : Rb_00b0d338 { Pr_00b0d338 p; Ro_00b0d338() {} virtual void v0(); };
struct Mi_00b0d338 : Ro_00b0d338 { Mi_00b0d338() {} virtual void v0(); };
struct De_00b0d338 : Mi_00b0d338 { u32 f16; V_00b0d338 a; Pq_00b0d338 c; Tr_00b0d338 d; virtual void v0(); De_00b0d338(); };
De_00b0d338::De_00b0d338() : f16(-1) { }
// as ._ZN11De_00b0d338C1Ev 00b0d338
// as ._ZN11De_00b0d338C2Ev 00b0d7a8
