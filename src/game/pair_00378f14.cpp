#include "wkc2.h"
#include "wkc2.h"
struct D { char z[508]; void* w; }; struct C { D* d; }; extern C* g_014fae3c; extern "C" { int fn_00039e24(u32); void fn_00333a98(void*); void fn_003340b0(void*, int); void fn_0003b008(void*, int); }
extern "C" void fn_00378f14(void* a, int, u32* p) { int k = fn_00039e24(*p); void* w = g_014fae3c->d->w; fn_00333a98(w); if (k == 0) fn_003340b0(w, 0); else if (k == 1) fn_003340b0(w, 1); else fn_003340b0(w, 2); fn_0003b008(a, 1); }
