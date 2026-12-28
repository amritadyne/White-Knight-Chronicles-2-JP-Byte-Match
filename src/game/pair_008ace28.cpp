#include "wkc2.h"
struct S { char p[4416]; short st, an; float f; };
extern "C" {
extern "C" void fn_008ace28(S* s) { if (s->st == 0) return; if (s->st == 1) { if (s->an >= 360) s->st = 2; } else if (s->st == 2) { if (s->an <= 0) s->st = 0; } if (s->f > 0.01f) { if (s->st == 1) s->an += 90; else if (s->st == 2) s->an -= 90; s->f -= 0.01f; } }
}
