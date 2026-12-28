#define GS_GROW grow
#include "wkc2_gtree.h"
struct Val_00be5730 { int k; Ref<2> r; Val_00be5730(const Val_00be5730& o) : k(o.k), r(o.r) {} };
typedef Tree<Val_00be5730, Alloc<3> > T_;
template T_::It T_::erase(T_::It w);
