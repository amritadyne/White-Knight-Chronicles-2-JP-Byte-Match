#include "wkc2_ref.h"

extern "C" void fn_010566a4(void*, u32);
struct Bs_002bda54 { Bs_002bda54() __asm__("fn_00bc4780"); virtual ~Bs_002bda54() __asm__("fn_01056694"); int x; };
struct D_002bda54 : Bs_002bda54 { Res a, b, c; D_002bda54(const Res& x, const Res& y, const Res& z); virtual ~D_002bda54(); void operator delete(void* p) { fn_010566a4(p, 20); } };
D_002bda54::D_002bda54(const Res& x, const Res& y, const Res& z) : a(x), b(y), c(z) {}
// as ._ZN10D_002bda54C1ERK3ResS2_S2_ 002bda54
