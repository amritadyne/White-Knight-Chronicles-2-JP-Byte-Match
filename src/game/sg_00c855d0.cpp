#include "wkc2.h"
extern "C" { void fn_00bc8190(void*) throw(); }
struct M_00c855d0 { ~M_00c855d0() __asm__("fn_00b89af8"); u32 z[9]; };
struct Ve_00c855d0 { u32 a; void* b; void* c; void* e; ~Ve_00c855d0() { if (b) { fn_00bc8190(b); } b = 0; c = 0; e = 0; } };
struct R_00c855d0 { static void operator delete(void* p) __asm__("fn_00bc8190"); virtual ~R_00c855d0() {} }; struct H_00c855d0 : R_00c855d0 {};
struct B_00c855d0 : R_00c855d0 { M_00c855d0 m;  virtual ~B_00c855d0() {} }; struct T_00c855d0_00c855d0 : B_00c855d0 { Ve_00c855d0 v; virtual ~T_00c855d0_00c855d0(); }; T_00c855d0_00c855d0::~T_00c855d0_00c855d0() {}
// as ._ZN19T_00c855d0_00c855d0D0Ev 00c855d0
// as ._ZN19T_00c855d0_00c855d0D1Ev 00c85680
