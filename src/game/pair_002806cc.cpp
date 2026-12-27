#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct Q { char p[3968]; int n; }; struct S { Q* q; float d; int on; float t; }; extern "C" int fn_002806cc(S* s) { Q* q = s->q; if (!s->on) return 0; s->t -= s->d; if (s->t <= 0.0f) return 0; return !id(q->n != 3); }
