#include "wkc2_ref.h"

struct D { char p[12]; Ref<1> r; ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 000c7044
