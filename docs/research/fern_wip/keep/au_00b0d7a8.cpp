extern "C" void stub_any();
#include "wkc2.h"
typedef vector float vf;
struct V { vf a, b; V() { a = (vf){0,0,0,0}; b = (vf){0,0,0,0}; } };
struct Rb { int rc; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };
struct Pr { u32 a, b; Pr() { b = 0; a = 0; } };
struct Pq { u32 a, b; Pq() { b = 0; a = 0; } };
struct Tr { u32 a; u32 b; void* c; Tr() { a = 0; b = 0; c = 0; } };
struct Ro : Rb { Pr p; Ro() {} virtual void v0(); };
struct Mi : Ro { Mi() {} virtual void v0(); };
struct De : Mi { int f16; V a; Pq c; Tr d; virtual void v0(); De(); };
De::De() : f16(-1) { }
// as ._ZN2DeC1Ev 00b0d7a8
