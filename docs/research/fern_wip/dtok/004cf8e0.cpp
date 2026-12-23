#include "wkc2_ref.h"

struct Bs { virtual ~Bs() __asm__("fn_000c3960"); char q[56]; };
struct D : Bs { Ref<2> r; virtual ~D(); };
D::~D() {}
// as ._ZN1DD2Ev 004cf8e0
