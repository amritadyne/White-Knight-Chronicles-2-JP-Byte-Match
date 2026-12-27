#include "wkc2.h"
struct O { char p[276]; int k; int z[3]; u32 a : 5, f : 1, b : 26; }; struct G { char p[32]; O* o; }; extern G* g_00346238_0; extern "C" void fn_0003fab4(void*, int);
extern "C" int fn_00346238(void* s) { O* o = g_00346238_0->o; int v = 0; if (o && o->k == 3) v = o->f; fn_0003fab4(s, v); return 1; }
