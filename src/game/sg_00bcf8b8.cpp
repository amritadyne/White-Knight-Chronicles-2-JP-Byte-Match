// Destructor of the counted list: takes every item out and frees it.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_0137bbe8[];
extern void* g_01354cd8[];
extern "C" void _ZdlPv(void*);
struct A_00bcf8b8 : L { ~A_00bcf8b8() { *(void***)this = g_01354cd8; clear(); } };
extern "C" void fn_00bcf8b8(A_00bcf8b8* b) { *(void***)b = g_0137bbe8; b->A_00bcf8b8::~A_00bcf8b8();  _ZdlPv(b); }
// as .fn_00bcf8b8 00bcf8b8
