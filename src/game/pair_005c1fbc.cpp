#include "wkc2.h"
struct T { s16 h; }; struct S { int z[3]; T t; }; extern "C" float fn_005a9630(float);
extern "C" void fn_005c1fbc(S* s, float v) { T* t = &s->t; t->h = (s16)fn_005a9630((s16)(t->h * v)); }
