// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354b80[];
extern void* g_01354ba8[];
struct A_00bcf4b4 : L { void d(void** v) { L* b = this; *(void***)b = v; clear(); } };
extern "C" void fn_00bcf4b4(A_00bcf4b4* b) { *(void***)b = g_01354b80; b->d(g_01354ba8); }
// as .fn_00bcf4b4 00bcf4b4
