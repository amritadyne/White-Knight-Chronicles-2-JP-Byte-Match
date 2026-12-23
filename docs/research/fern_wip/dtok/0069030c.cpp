#include "wkc2_ref.h"

struct D { virtual ~D(); char q[148]; Ref<2> r; };
D::~D() {}
// as ._ZN1DD0Ev 0069030c
// as ._ZN1DD1Ev 0069040c
