#include "wkc2.h"
struct Sv { u32 t, v; }; extern "C" u32 fn_00041b4c(Sv*); extern "C" float fn_00041b94(Sv*); extern "C" const char* fn_00041bd0(Sv*);
struct V4 { union { float f[4]; u32 w[4]; }; V4() {} V4(float a, float b, float c, float d) { f[0] = a; f[1] = b; f[2] = c; f[3] = d; } }; struct F4 { float f[4]; }; struct S { char p[5460]; V4 a, b, c; };
static inline void rd(float* f, Sv* a) { for (int i = 0; i < 4; i++) { f[i] = fn_00041b94(a); a++; } }
extern "C" int fn_00523944(Sv* v, int n, S** ps) { S* s = *ps; F4 a, b, c; rd(a.f, v); v += 4; rd(b.f, v); v += 4; rd(c.f, v); s->a = V4(a.f[0], a.f[1], a.f[2], a.f[3]); s->b = V4(b.f[0], b.f[1], b.f[2], b.f[3]); s->c = V4(c.f[0], c.f[1], c.f[2], c.f[3]); return 0; }
