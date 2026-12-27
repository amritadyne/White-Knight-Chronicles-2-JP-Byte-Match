#include "wkc2.h"
#include "wkc2_vmath.h"
struct V0 { V0& operator=(const V0&) { return *this; } }; struct F4 { float x, y, z, w; F4& operator=(const F4& a) { x = a.x; y = a.y; z = a.z; w = a.w; return *this; } }; struct T { float m0, m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15; vf4 a, b, c; float f0, f1, f2, f3, f4, f5; u32 g, h; u64 i; u32 j; u8 k0, k1, k2, k3; V0 z; }; struct S { char p[304]; T t; }; 
extern "C" void fn_0008e32c(S* s, T* t) { *t = s->t; }
