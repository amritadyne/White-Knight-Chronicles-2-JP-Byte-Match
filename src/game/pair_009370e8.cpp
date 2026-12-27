#include "wkc2.h"
struct D { char p[24]; char a[60]; char b[144]; char c[4]; }; struct H { char** p; int o; D* get() { return (D*)(*p + o); } }; struct S { char p[24]; H h; };
extern "C" void* fn_009370e8(S* s, int k) { if (k == 1) return s->h.get()->a; if (k == 2) return s->h.get()->b; if (k == 3) return s->h.get()->c; return 0; }
