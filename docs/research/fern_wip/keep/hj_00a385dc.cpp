#include "wkc2.h"
struct R6 { int a[6]; }; struct R9 { R6 r; int z[3]; };
extern "C" u32 fn_00a38034(R9*, u32);
u32 f(R6* o, u32 x) { if (!o) return 3; R9 t; u32 r = fn_00a38034(&t, x); *o = t.r; return r; }
// as ._Z1fP2R6j 00a385dc
