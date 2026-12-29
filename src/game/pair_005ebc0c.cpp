#include "wkc2.h"
struct V { char p[20]; float f20, f24; }; struct O { char p[312]; float f312; }; struct H { O* k0; };
struct S { char p[5128]; V* k5128; char p1[72]; H* k5204; char p2[12]; u8 b5220; char p3[23]; s16 h5244, h5246; };
extern "C" void fn_005ebc0c(S* s) { if (!s->b5220) return; if (!s->k5128) return; bool r = false;
if (s->k5128->f20 > 0.5f) { s->h5244 = (s->h5244 + 3) % 360; r = true; } else if (s->k5128->f20 < -0.5f) { s->h5244 -= 3; r = true; if (s->h5244 < 0) s->h5244 += 360; }
if (s->k5128->f24 > 0.5f) { s->h5246 -= 3; if (s->h5246 < -30) s->h5246 = -30; } else if (s->k5128->f24 < -0.5f) { s->h5246 += 3; if (s->h5246 > 50) s->h5246 = 50; }
if (r && s->k5204 && s->k5204->k0) s->k5204->k0->f312 = s->h5244 * 0.0174532924f; s->k5128 = 0; }
