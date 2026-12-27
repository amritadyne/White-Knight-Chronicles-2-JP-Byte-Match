#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void fn_00bc31f0(void*, const char*); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct E { char p[192]; }; struct D { char p[97]; E e[20]; }; struct A { int x; D* d; char* at(int i) { return d->e[i].p; } };
extern "C" void fn_0041e830(A* a, u32 i, const char* s) { if (i >= 20) return; fn_00bc2f30(a->at(i), 0, 192); if (s) fn_00bc31f0(a->at(i), s); }
