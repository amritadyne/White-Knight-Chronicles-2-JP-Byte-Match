#include "wkc2.h"
struct V { float x, y, z, w; }; struct S { char p[120]; float a, b; };
extern "C" {
extern "C" void fn_004d9b9c(V* o, S* s) {  o->x = 0; float d = s->b - s->a; if (d * d >= 1e-4f) { o->x = 1.0f / d; o->y = -s->a / d; } else { o->x = 0; o->y = 1.0f; } o->z = 0; o->w = 0;  }
}
