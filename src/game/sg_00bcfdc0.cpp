// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bc08[];
extern "C" void _ZdlPv(void*);
extern "C" void fn_00bcfdc0(L* l) { *(void***)l = g_0137bc08; l->clear(); _ZdlPv(l); }
// as .fn_00bcfdc0 00bcfdc0
