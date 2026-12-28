// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bba8[];
extern void* g_0137bbe0[];
extern void* g_0137bc28[];
extern "C" void _ZdlPv(void*);
struct A_00bcee0c : L { ~A_00bcee0c() { *(void***)this = g_0137bc28; clear(); } };
struct M_00bcee0c : A_00bcee0c { ~M_00bcee0c() { *(void***)this = g_0137bbe0; } };
struct B_00bcee0c : M_00bcee0c { ~B_00bcee0c() { *(void***)this = g_0137bba8; } };
extern "C" void fn_00bcee0c(B_00bcee0c* b) { b->B_00bcee0c::~B_00bcee0c(); _ZdlPv(b); }
// as .fn_00bcee0c 00bcee0c
