#include "wkc2_ref.h"

extern "C" void fn_010566a4(void*, u32);
struct Bs_00c170e4 { Bs_00c170e4() __asm__("fn_00bc4780"); virtual ~Bs_00c170e4() __asm__("fn_01056694"); int x; };
struct D_00c170e4 : Bs_00c170e4 { Res a, b, c; D_00c170e4(const Res& x, const Res& y, const Res& z); virtual ~D_00c170e4(); void operator delete(void* p) { fn_010566a4(p, 20); } };
D_00c170e4::~D_00c170e4() {}
// as ._ZN10D_00c170e4D0Ev 00c170e4
