#include "wkc2.h"
#include "wkc2.h"
typedef void* P;
extern "C" { void fn_00bc3c70(P, P); void fn_00bc3a10(P); void fn_00bc3c80(P); void fn_00bc3c90(P, P); void fn_00bc3a20(P); void fn_00bc3a40(P); P fn_00096b70(); }
struct V4 { union { struct { float x, y, z, w; }; vector float v; }; V4() {} V4(const V4& o) { v = o.v; } V4& operator=(const V4& o) { v = o.v; return *this; } };
struct Q { char z[8]; P o; }; struct S { char z[16]; V4 v; int z1; Q* q; };
extern "C" void fn_0009b0e8(S* s) { if (!fn_00096b70()) return; V4 v; v.x = 0; v.y = 1.0f; v.z = 0; v.w = 0; s->v = v; fn_00bc3a20(fn_00096b70()); if (s->q && s->q->o != fn_00096b70()) fn_00bc3c90(fn_00096b70(), s->q); fn_00bc3a40(fn_00096b70()); }
