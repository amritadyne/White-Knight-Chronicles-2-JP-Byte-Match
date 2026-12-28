#include "wkc2.h"

#include "wkc2_vmath.h"
#include "wkc2_ppu.h"
extern "C" struct Vt { virtual void _0(); virtual void _1(); virtual void _2(); virtual void _3(); virtual void _4(); virtual void _5(); virtual void _6(); virtual vf4* g(); }; struct S { u32 z; Vt* a; Vt* b; }; extern "C" { void fn_0053649c(Vt*, void*); int fn_005378b8(S* s, vf4* p) { Vt* o = s->b; Vt* q = s->a; if (!o) o = q; vf4 d; fn_0053649c(o, &d); vf4 v = vec_sub(*o->g(), *p); if (vec_all_gt((vf4)VF4(0.0f), vec_splat(dot3(d, v), 0))) return 1; return 0; } }
