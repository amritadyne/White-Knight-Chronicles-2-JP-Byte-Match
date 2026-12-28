// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bba8[];
extern void* g_0137bbe0[];
extern void* g_0137bc28[];
struct A_00bcfb4c : L { ~A_00bcfb4c() { *(void***)this = g_0137bc28; clear(); } };
struct M_00bcfb4c : A_00bcfb4c { ~M_00bcfb4c() { *(void***)this = g_0137bbe0; } };
struct B_00bcfb4c : M_00bcfb4c { ~B_00bcfb4c() { *(void***)this = g_0137bba8; } };
extern "C" void fn_00bcfb4c(B_00bcfb4c* b) { b->B_00bcfb4c::~B_00bcfb4c(); }
// as .fn_00bcfb4c 00bcfb4c
