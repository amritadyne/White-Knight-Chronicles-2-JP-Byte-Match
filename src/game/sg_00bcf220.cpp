// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354c18[];
extern void* g_01354c40[];
struct A_00bcf220 : L { void d(void** v) { L* b = this; *(void***)b = v; clear(); } };
extern "C" void fn_00bcf220(A_00bcf220* b) { *(void***)b = g_01354c18; b->d(g_01354c40); }
// as .fn_00bcf220 00bcf220
