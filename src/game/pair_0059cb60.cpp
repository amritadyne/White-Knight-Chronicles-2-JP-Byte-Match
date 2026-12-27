#include "wkc2.h"
extern "C" { extern u32 g_any; struct M { u8 k; char p[21]; s16 v; }; struct A { M* m; }; float fn_005a2b20(float); u32 __attribute__((noinline)) stub_0059a0f4(A*) { return g_any; }
extern "C" float fn_0059cb60(A* a) { u32 t = stub_0059a0f4(a); if (a->m->k == 0) { if (t == 1382915126U || t == 3877919318U) return fn_005a2b20(a->m->v); } return 0.0f; } }
