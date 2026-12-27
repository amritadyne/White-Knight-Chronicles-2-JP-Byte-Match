#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" void* fn_00bc3e60(void*, void*, void*, int);
extern "C" void fn_00bc39e0(void*);
extern "C" void* fn_00bc39f0(void*);
extern "C" void fn_00bc5bb0(void*, Res, u32, u32);
extern "C" void* fn_00bc3790(void*, const char*);
extern "C" void fn_004d3df8(void*, Res);
extern "C" void fn_004d3d24(void*, Res);
struct G1 { char p[296]; void* f296; }; struct Gg { char p[12]; G1* f12; }; extern "C" Gg* g_014fae3c; extern "C" char g_0135c548[], g_0135c948[];
struct Xx { char p[24]; Xx() { fn_00bc39e0(this); } void* get() { return fn_00bc39f0(this); } };
struct A { char p[24]; u32 a, b; };
extern "C" int fn_001ca6f8(A* t) { void* o = g_014fae3c->f12->f296; void* p; if (o && (p = fn_00bc3e60(o, g_0135c548, g_0135c948, 0))) { Xx x; Res r(x.get()); fn_00bc5bb0(&x, r, t->a, t->b); Res q(fn_00bc3790(r.p, "flash_01")); fn_004d3df8(p, q); q = Res(fn_00bc3790(r.p, "flash_02")); fn_004d3d24(p, q); } return 1; }
