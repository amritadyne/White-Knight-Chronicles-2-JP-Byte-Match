// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354c40[];
extern "C" void fn_00bd0198(L* l) { *(void***)l = g_01354c40; l->clear(); }
