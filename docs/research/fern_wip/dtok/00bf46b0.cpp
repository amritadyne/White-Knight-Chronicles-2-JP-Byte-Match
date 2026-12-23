#include "wkc2_ref.h"

struct D { Ref<1> r; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00bf46b0
// as ._ZN1DD2Ev 00bf45fc
