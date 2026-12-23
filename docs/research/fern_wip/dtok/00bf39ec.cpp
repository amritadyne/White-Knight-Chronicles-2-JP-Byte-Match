#include "wkc2_ref.h"

struct Bs { virtual ~Bs() __asm__("fn_00032ff0"); char q[48]; };
struct D : Bs { Ref<1> r; virtual ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00bf39ec
