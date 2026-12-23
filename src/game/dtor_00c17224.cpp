#include "wkc2_ref.h"

extern "C" void fn_010566a4(void*, u32);
struct Bs_00c17224 { Bs_00c17224() __asm__("fn_00bc4780"); virtual ~Bs_00c17224() __asm__("fn_01056694"); int x; };
struct D_00c17224 : Bs_00c17224 { Res a, b, c; D_00c17224(const Res& x, const Res& y, const Res& z); virtual ~D_00c17224(); void operator delete(void* p) { fn_010566a4(p, 20); } };
D_00c17224::~D_00c17224() {}
// as ._ZN10D_00c17224D1Ev 00c17224
