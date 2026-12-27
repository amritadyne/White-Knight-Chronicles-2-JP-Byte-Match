#include "wkc2.h"
struct G { char p[1432]; float lo; char q[16]; float d; }; struct H { char p[136]; G* q; }; extern H* g_005c9730_0; struct S { char p[48]; float v; };
extern "C" int fn_005c9730(S* s, int x) { G* g = g_005c9730_0->q; s->v -= g->d; if (s->v <= g->lo) s->v = g->lo; if (x) s->v = g->lo; return 0; }
