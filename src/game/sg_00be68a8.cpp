#define GS_GROW grow
#include "wkc2_gtree.h"
struct Val_00be68a8 { int k; Ref<1> r; Val_00be68a8(const Val_00be68a8& o) : k(o.k), r(o.r) {} };
typedef Tree<Val_00be68a8, Alloc<3> > T_;
template T_::It T_::insert(bool left, T_::Node* w, const Val_00be68a8& v);
