#include "wkc2.h"
struct R { int a[3]; u8 c; char p[3]; union { struct { u32 z : 31; u32 f : 1; }; u32 k; }; int d[4]; }; struct B { char p[28]; R* e; char q[14]; s16 n; u32 z : 10; bool f : 1; u32 y : 21; }; struct G { int z; B* b; }; extern "C" G g_0152de04; extern "C" int fn_00bc9020(void*); 
extern "C" int fn_009acb88(char* s, int n) { B* g = g_0152de04.b; if (g->f) return 1; R* r = &g->e[g->n]; if (fn_00bc9020(s)) r->f = 1; else r->f = 0; if (n > 1) r->c = fn_00bc9020(s + 8); return 1; }
