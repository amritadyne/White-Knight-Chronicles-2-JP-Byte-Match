#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct V0 { V0() __asm__("fn_00bc4780"); virtual ~V0(); virtual void k(); int a; };
struct V1 : V0 { V1() {} virtual ~V1(); virtual void k(); };
struct V2 : V1 { V2() {} virtual ~V2(); virtual void k(); };
struct D_000c37d4 : V2 { void* v; D_000c37d4(void*); virtual ~D_000c37d4(); virtual void k(); };
D_000c37d4::D_000c37d4(void* x) : v(x) {}
