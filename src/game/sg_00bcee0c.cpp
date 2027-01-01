// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354bd0[];
extern void* g_01354c18[];
extern void* g_01354c40[];
extern "C" void _ZdlPv(void*);
struct A_00bcee0c : L { ~A_00bcee0c() { *(void***)this = g_01354c40; clear(); } };
struct M_00bcee0c : A_00bcee0c { ~M_00bcee0c() { *(void***)this = g_01354c18; } };
struct B_00bcee0c : M_00bcee0c { ~B_00bcee0c() { *(void***)this = g_01354bd0; } };
extern "C" void fn_00bcee0c(B_00bcee0c* b) { b->B_00bcee0c::~B_00bcee0c(); _ZdlPv(b); }
// as .fn_00bcee0c 00bcee0c
