#include "wkc2.h"
struct B { char p[264]; void* c; }; struct A { char p[8]; B* b; }; struct G { char p[108]; A* a; }; extern G* g_003fc0f4_0; extern "C" void fn_003de458(void*, const char*, int);
extern "C" void fn_003fc0f4(void* z, int x) { if (x < 0) x = 0; else if (x > 999999999) x = 999999999; B* b = g_003fc0f4_0->a->b; if (b) fn_003de458(b->c, "TFirmsPoints", x); }
