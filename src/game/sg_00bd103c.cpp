// Destructor of the counted list: takes every item out.
#include "wkc2_olist.h"
typedef OList<OItem> L; typedef OItem I;
extern void* g_01354b58[];
extern void* g_01354b80[];
extern void* g_01354ba8[];
extern "C" void _ZdlPv(void*);
struct A : L { ~A() { *(void***)this = g_01354ba8; clear(); } };
struct M : A { ~M() { *(void***)this = g_01354b80; } };
struct B : M { ~B() { *(void***)this = g_01354b58; } };
extern "C" void fn_00bd103c(B* b) { b->B::~B(); _ZdlPv(b); }
