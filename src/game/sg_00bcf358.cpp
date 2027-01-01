// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbc8[];
extern void* g_01354ba8[];
extern "C" void _ZdlPv(void*);
struct A_00bcf358 : L { ~A_00bcf358() { *(void***)this = g_01354ba8; clear(); } };
extern "C" void fn_00bcf358(A_00bcf358* b) { *(void***)b = g_0137bbc8; b->A_00bcf358::~A_00bcf358();  _ZdlPv(b); }
// as .fn_00bcf358 00bcf358
