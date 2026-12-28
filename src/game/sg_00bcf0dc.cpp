// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbb0[];
extern void* g_0137bbe8[];
extern void* g_0137bc08[];
struct A_00bcf0dc : L { ~A_00bcf0dc() { *(void***)this = g_0137bc08; clear(); } };
struct M_00bcf0dc : A_00bcf0dc { ~M_00bcf0dc() { *(void***)this = g_0137bbe8; } };
struct B_00bcf0dc : M_00bcf0dc { ~B_00bcf0dc() { *(void***)this = g_0137bbb0; } };
extern "C" void fn_00bcf0dc(B_00bcf0dc* b) { b->B_00bcf0dc::~B_00bcf0dc(); }
// as .fn_00bcf0dc 00bcf0dc
