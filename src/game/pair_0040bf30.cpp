#include "wkc2.h"
#include "wkc2_vmath.h"
struct F4 { float x, y, z, w; }; struct Q { char z[12]; struct { char p[2944]; float f[4][4]; } t; }; struct S { int z; Q* q; };
extern "C" void fn_0040bf30(S* s, u32 i, vf4 v, float w) { Q* q = s->q; if (!q) return; if (i >= 4) return; const float* f = (const float*)(u32)&v; q->t.f[i][0] = f[0]; q->t.f[i][1] = f[1]; q->t.f[i][2] = f[2]; q->t.f[i][3] = w; }
