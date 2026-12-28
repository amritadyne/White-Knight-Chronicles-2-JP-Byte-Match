// Deleting destructor of a two-level class; small-block heap.
#include "wkc2.h"
extern "C" void fn_000f3500(void* heap, void* p, u32 size);
struct B { virtual void k(); virtual ~B() { } u32 z; };
struct M : B { };
struct Y : M { virtual ~Y() { } };
extern "C" void fn_00c1b99c(Y* o) { o->Y::~Y(); fn_000f3500(0, o, 8); }
