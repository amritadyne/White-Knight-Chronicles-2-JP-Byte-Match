#include "wkc2_ref.h"

struct D { Ref<2> r; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00bf4764
