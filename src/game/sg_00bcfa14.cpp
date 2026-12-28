// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbe8[];
extern void* g_0137bc08[];
struct A_00bcfa14 : L { void d(void** v) { L* b = this; *(void***)b = v; clear(); } };
extern "C" void fn_00bcfa14(A_00bcfa14* b) { *(void***)b = g_0137bbe8; b->d(g_0137bc08); }
// as .fn_00bcfa14 00bcfa14
