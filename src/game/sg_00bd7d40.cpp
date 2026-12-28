#define GS_AI __attribute__((always_inline))
#define GT_ERASE_AI __attribute__((always_inline))
#include "wkc2_gtree.h"
struct Val_00bd7d40 { int k; Ref<2> r; Val_00bd7d40(const Val_00bd7d40& o) : k(o.k), r(o.r) {} };
typedef Tree<Val_00bd7d40, Alloc<3> > T_;
struct Own_bd7d40 { int a, b; T_ t; GS_AI void drop(u32 n) { t.erase(*(T_::It*)&n); } };
extern "C" void fn_00bd7d40(Own_bd7d40* o, T_::It n) { o->drop(*(u32*)&n); }
