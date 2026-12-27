#include "wkc2.h"
extern "C" struct T { bool k; char p[21]; s16 h; }; struct S { T* t; }; extern "C" void fn_005a16c8(S* s, s8 v) { T* p = s->t; T* q = 0; if (!p->k) q = p; q->h = v; }
