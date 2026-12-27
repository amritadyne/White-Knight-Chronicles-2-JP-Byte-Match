#include "wkc2.h"
struct S { int k; float f; float g; char p[9]; u8 b; };
extern "C" void fn_004dfe38(S* s, int on) { if (s->k == 1 || s->k == 2) { s->f = 1.0f; s->g = 0; s->k = 3; } if (on) { s->k = 0; s->f = -2.0f; s->g = 0; s->b = 0; } }
