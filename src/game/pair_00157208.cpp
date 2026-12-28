#include "wkc2.h"
typedef vector float vf; struct S { char p[304]; float a, b, c; }; extern "C" float fn_00bc2f20(float, float); inline float na(float a) { const float pi = 3.14159265f; if (a > pi) a -= 2 * pi * (float)((int)((a - pi) / (2 * pi)) + 1); else if (a <= -pi) a += 2 * pi * (float)((int)((-pi - a) / (2 * pi)) + 1); return a; } 
extern "C" {
#include "wkc2_ppu.h"
extern "C" void fn_00157208(S* s, vf* v) { vf x = *v; float r = na(fn_00bc2f20(vec_extract(x, 0), vec_extract(x, 2))); s->a = s->c = r; }
}
