// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354c68[];
extern void* g_01354cb0[];
extern void* g_01354cd8[];
extern "C" void _ZdlPv(void*);
struct A_00bcef74 : L { ~A_00bcef74() { *(void***)this = g_01354cd8; clear(); } };
struct M_00bcef74 : A_00bcef74 { ~M_00bcef74() { *(void***)this = g_01354cb0; } };
struct B_00bcef74 : M_00bcef74 { ~B_00bcef74() { *(void***)this = g_01354c68; } };
extern "C" void fn_00bcef74(B_00bcef74* b) { b->B_00bcef74::~B_00bcef74(); _ZdlPv(b); }
// as .fn_00bcef74 00bcef74
