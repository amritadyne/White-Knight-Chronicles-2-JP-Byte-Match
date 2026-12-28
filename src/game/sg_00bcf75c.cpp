// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbe0[];
extern void* g_0137bc28[];
extern "C" void _ZdlPv(void*);
struct A_00bcf75c : L { ~A_00bcf75c() { *(void***)this = g_0137bc28; clear(); } };
extern "C" void fn_00bcf75c(A_00bcf75c* b) { *(void***)b = g_0137bbe0; b->A_00bcf75c::~A_00bcf75c();  _ZdlPv(b); }
// as .fn_00bcf75c 00bcf75c
