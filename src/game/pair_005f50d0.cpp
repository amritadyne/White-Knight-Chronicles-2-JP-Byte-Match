#include "wkc2.h"
extern "C" struct Q { char p[8]; int k; int n; bool h() const { return n != 0; } }; struct S { char p[4008]; Q* q; char r[432]; int m; }; extern "C" int fn_005f50d0(S* s) { if (s->q) { Q& q = *s->q; if (q.k != 2) return 0; if (s->m != 1) return 1; return !q.h(); } return 0; }
