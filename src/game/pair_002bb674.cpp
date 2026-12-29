#include "wkc2.h"
extern "C" { void fn_00bc37a0(void*); void fn_00bc3740(void*); } struct Rc { void* p; Rc() : p(0) {} Rc(void* o) : p(o) { if (p) fn_00bc37a0(p); } Rc(const Rc& o) : p(o.p) { if (p) fn_00bc37a0(p); } ~Rc() { if (p) { fn_00bc3740(p); p = 0; } } };
struct M; extern M* g_01550c20; extern "C" void fn_00bc4790(M*, void*); struct S { char p[168]; Rc a, b; Rc v[3]; };
extern "C" void fn_002bb674(S* s) { M* m = g_01550c20; { Rc h(s->a); fn_00bc4790(m, h.p); } for (int i = 0; i < 3; i++) { if (s->v[i].p) { Rc h(s->v[i]); fn_00bc4790(m, h.p); } } { Rc h(s->b); fn_00bc4790(m, h.p); } }
