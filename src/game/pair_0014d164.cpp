#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); };
struct X : Bs { void* self; X() { self = this; } virtual ~X(); virtual void k(); };
struct D_0014d164 { X x; u64 a : 1; u64 b : 1; u64 c : 62; char q[32]; u32 i312; char r[4096]; u32 i4412; D_0014d164(); };
D_0014d164::D_0014d164() {
a = 0;
b = 0;
i312 = 0;
i4412 = 0;
}
