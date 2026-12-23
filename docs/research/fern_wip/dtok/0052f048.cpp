#include "wkc2_ref.h"

struct D { Ref<1> r; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 0052f048
