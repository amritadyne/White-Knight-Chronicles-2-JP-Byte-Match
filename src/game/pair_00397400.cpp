#include "wkc2.h"
extern "C" struct S { char p[4848]; char q[14]; u8 x[16]; }; extern "C" u8 fn_00397400(S* s, int i, int d) { int v = s->x[i] + d; v = v > 255 ? 255 : v; v = v < 0 ? 0 : v; s->x[i] = v; return v; }
