// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bc08[];
extern "C" void fn_00bcfc90(L* l) { *(void***)l = g_0137bc08; l->clear(); }
// as .fn_00bcfc90 00bcfc90
