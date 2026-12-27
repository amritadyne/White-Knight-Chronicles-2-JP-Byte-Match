#include "wkc2.h"
#include "wkc2_vmath.h"
 struct V0 { V0& operator=(const V0&) { return *this; } }; struct F4 { float x, y, z, w; F4& operator=(const F4& a) { x = a.x; y = a.y; z = a.z; w = a.w; return *this; } }; struct T : V0 { float m0, m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15; vf4 a, b, c; float f0, f1, f2, f3, f4, f5; u32 g, h; u64 i; u32 j; bool k0, k1, k2, k3; }; struct S { char p[144]; T t; T u; };  
extern "C" void fn_0008eaa0(S* s) { s->t = s->u; }

