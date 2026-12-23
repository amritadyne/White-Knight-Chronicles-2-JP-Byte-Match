#include "wkc2_ref.h"

struct D { virtual ~D(); char q[148]; Ref<2> r; };
D::~D() {}
// as ._ZN1DD2Ev 0068eb58
