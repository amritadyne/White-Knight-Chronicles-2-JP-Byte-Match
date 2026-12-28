// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbd8[];
extern void* g_0137bce8[];
extern void* g_0137bc18[];
struct N : L { ~N() { clear(); } };
struct A : N { ~A() { *(void***)this = g_0137bc18; } };
struct M : A { ~M() { *(void***)this = g_0137bce8; } };
struct K : M { };
struct B : K { ~B() { *(void***)this = g_0137bbd8; } };
extern "C" void fn_00bd0ef0(B* b) { b->B::~B(); }
