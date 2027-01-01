// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354bd0[];
extern void* g_01354c18[];
extern void* g_01354c40[];
struct A_00bcfb4c : L { ~A_00bcfb4c() { *(void***)this = g_01354c40; clear(); } };
struct M_00bcfb4c : A_00bcfb4c { ~M_00bcfb4c() { *(void***)this = g_01354c18; } };
struct B_00bcfb4c : M_00bcfb4c { ~B_00bcfb4c() { *(void***)this = g_01354bd0; } };
extern "C" void fn_00bcfb4c(B_00bcfb4c* b) { b->B_00bcfb4c::~B_00bcfb4c(); }
// as .fn_00bcfb4c 00bcfb4c
