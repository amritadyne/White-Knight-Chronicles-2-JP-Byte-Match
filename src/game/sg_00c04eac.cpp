#define GS_GROW grow
#define GT_ERASE_AI __attribute__((always_inline))
#include "wkc2_gtree.h"
struct Val_00c04eac { int k; Ref<2> r; Val_00c04eac(const Val_00c04eac& o) : k(o.k), r(o.r) {} };
typedef Tree<Val_00c04eac, Alloc<3> > T_;
struct Own_c04eac { T_ t; GT_ERASE_AI void drop(T_::It n) { t.erase(n); } };
extern "C" void fn_00c04eac(Own_c04eac* o, T_::It n) { o->drop(n); }
