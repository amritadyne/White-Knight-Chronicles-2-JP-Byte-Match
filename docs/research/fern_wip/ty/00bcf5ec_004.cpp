// flags: -O2
// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbd8[];
extern void* g_0137bc18[];
extern void* g_0137bce8[];
extern "C" void _ZdlPv(void*);
struct A : L { ~A() { unsigned long long h = (u32)this; *(void***)(u32)h = g_0137bc18; clear(); } };
struct M : A { ~M() { *(void***)this = g_0137bce8; } };
extern "C" void fn_00bcf5ec(M* b) { *(void***)b = g_0137bbd8; b->M::~M(); _ZdlPv(b); }
