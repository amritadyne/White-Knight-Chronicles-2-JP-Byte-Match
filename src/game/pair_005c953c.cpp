#include "wkc2.h"
struct T { char p[1472]; float d; }; struct G { char p[136]; T* t; }; extern G* g_005c953c_0; struct S { char p[68]; float f; int z[2]; u8 k; };
extern "C" int fn_005c953c(S* s) { T* t = g_005c953c_0->t; if (!t) return 0; if (s->k == 4) { s->f -= t->d; if (s->f <= 0.0f) s->f = 0.0f; } return 0; }
