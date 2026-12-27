#include "wkc2.h"
struct P3 { float x, y, z; P3() {} P3(float a, float b, float c) : x(a), y(b), z(c) {} void set(float a, float b, float c) { x = a; y = b; z = c; } }; struct S { P3 a, b, c; float f; int g, h; };
extern "C" void fn_00525838(S* s) { s->a.set(0, 0, 0); s->b.set(0, 0, 0); s->c.set(0, 0, 0); s->f = 0; s->g = 0; s->h = -1; }
