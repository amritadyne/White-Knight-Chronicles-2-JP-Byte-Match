#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct Q { char p[4444]; int n; }; struct S { char p[284]; Q* q; }; extern "C" int fn_006542e0(S* s) { return s->q ? !id(s->q->n != 18) : 0; }
