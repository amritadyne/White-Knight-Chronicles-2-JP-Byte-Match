#include "wkc2_ref.h"

extern "C" void fn_010566a4(void*, u32);
struct Bs { Bs() __asm__("fn_00bc4780"); virtual ~Bs() __asm__("fn_01056694"); int x; };
struct D : Bs { Res a, b, c; D(const Res& x, const Res& y, const Res& z); virtual ~D(); void operator delete(void* p) { fn_010566a4(p, 20); } };
D::D(const Res& x, const Res& y, const Res& z) : a(x), b(y), c(z) {}
// as ._ZN1DC1ERK3ResS2_S2_ 002bd90c
