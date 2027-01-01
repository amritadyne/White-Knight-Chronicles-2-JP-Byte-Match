// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354ba8[];
extern "C" void fn_00bcff14(L* l) { *(void***)l = g_01354ba8; l->clear(); }
// as .fn_00bcff14 00bcff14
