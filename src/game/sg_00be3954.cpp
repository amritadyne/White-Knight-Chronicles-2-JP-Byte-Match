#define GS_AI __attribute__((always_inline))
#include "wkc2_gtree.h"
struct Val_00be3954 { int k; Ref<1> r; Val_00be3954(const Val_00be3954& o) : k(o.k), r(o.r) {} };
typedef Tree<Val_00be3954, Alloc<3> > T_;
template T_::It T_::erase(T_::It w);
