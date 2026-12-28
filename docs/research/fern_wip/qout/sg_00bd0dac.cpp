// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bce8[];
extern void* g_0137bbc8[];
extern void* g_0137bc18[];
struct A : L { ~A() { *(void***)this = g_0137bc18; clear(); } };
struct M : A { ~M() { *(void***)this = g_0137bbc8; } };
struct B : M { ~B() { *(void***)this = g_0137bce8; } };
extern "C" void fn_00bd0dac(B* b) { b->B::~B(); }
