extern "C" void stub_any();
#include "wkc2.h"
struct V_00b135b4 { virtual void v0(); virtual void v1(); virtual void v2(); virtual u32 v3(int, int, int, int, int, u32*); }; struct H_00b135b4 { V_00b135b4* o; };
u32 f_00b135b4(H_00b135b4* h, int a, int b, int c, int d, int e, u32 z) { u32 q = z; return h->o->v3(a, b, c, d, e, &q); }
// as ._Z10f_00b135b4P10H_00b135b4iiiiij 00b135b4
