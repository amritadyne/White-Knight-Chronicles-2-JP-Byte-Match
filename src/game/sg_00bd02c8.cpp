// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bc28[];
extern "C" void _ZdlPv(void*);
extern "C" void fn_00bd02c8(L* l) { *(void***)l = g_0137bc28; l->clear(); _ZdlPv(l); }
