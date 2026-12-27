#include "wkc2.h"
static inline int inc(volatile int* c) { ++*c; return *c; } static inline int dec(volatile int* c) { --*c; return *c; } struct O { virtual ~O(); int n; void add() { inc(&n); } void rel() { if (dec(&n) == 0) delete this; } }; struct Rp { O* p; Rp() : p(0) {} Rp(O* q) : p(q) { if (p) p->add(); } ~Rp() { if (p) { p->rel(); p = 0; } } Rp& operator=(const Rp& o) { if (this != &o) { if (p) { p->rel(); p = 0; } p = o.p; if (p) p->add(); } return *this; } };
extern "C" struct S { char z[88]; Rp r; }; extern "C" int fn_005dc1c4(S* s) { s->r = Rp(); return 1; }
