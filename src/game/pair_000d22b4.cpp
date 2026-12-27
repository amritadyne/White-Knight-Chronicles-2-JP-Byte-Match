#include "wkc2.h"
extern "C" struct S { char p[80]; float f[16]; }; extern "C" void fn_000d22b4(S* s, int i, float x, float y, float z, float w) { s->f[i * 4] = x; s->f[i * 4 + 1] = y; s->f[i * 4 + 2] = z; s->f[i * 4 + 3] = w; }
