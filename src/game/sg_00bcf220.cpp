// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbe0[];
extern void* g_0137bc28[];
struct A_00bcf220 : L { void d(void** v) { L* b = this; *(void***)b = v; clear(); } };
extern "C" void fn_00bcf220(A_00bcf220* b) { *(void***)b = g_0137bbe0; b->d(g_0137bc28); }
// as .fn_00bcf220 00bcf220
