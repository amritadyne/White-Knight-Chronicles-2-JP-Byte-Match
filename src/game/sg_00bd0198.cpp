// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bc28[];
extern "C" void fn_00bd0198(L* l) { *(void***)l = g_0137bc28; l->clear(); }
