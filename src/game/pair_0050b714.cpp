#include "wkc2.h"
struct N { struct X* k0; u32 k4; u16 k8; }; struct H { u16 n; char p[10]; N** a; N* at(u32 i) const { return i ? &(*a)[i - 1] : 0; } };
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); char p[24]; u8 k28; char q[35]; };
struct S { char p[112]; char k112[144]; char k256[304]; H k560; char q[236]; O k812; O k876; };
extern "C" void fn_005187c8(void*);
extern "C" void fn_00518a4c(O*);
static inline void sp(O* o) { if (o->k28) { o->v5(); fn_00518a4c(o); } }
extern "C" void fn_0050b714(S* s) { fn_005187c8(s->k112); fn_005187c8(s->k256); H* h = &s->k560; for (N* n = h->at(h->n); n; n = h->at(n->k8)) if (n->k0) fn_005187c8(n->k0); sp(&s->k812); sp(&s->k876); }
