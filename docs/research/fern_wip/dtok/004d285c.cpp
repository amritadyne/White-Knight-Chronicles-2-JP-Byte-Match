#include "wkc2_ref.h"

struct Bs { virtual ~Bs() __asm__("fn_000c3960"); char q[3088]; };
struct D : Bs { Res a, b; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 004d285c
