#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct Q { char p[196]; int n; }; struct S { char p[4420]; Q* q; }; extern "C" int fn_0083d91c(S* s) { return s->q ? !id(s->q->n != 0) : 0; }
