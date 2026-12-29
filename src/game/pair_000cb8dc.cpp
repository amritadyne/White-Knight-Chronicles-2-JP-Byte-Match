#include "wkc2.h"
extern "C" { void fn_00bc3740(void*); void fn_000d8d8c(void*); void fn_000c3918(void*); }
struct Rc { void* p; void clr() { if (p) { fn_00bc3740(p); p = 0; } } }; struct S { char p[252]; char k252[32]; Rc k284; struct { Rc a[2], b[2]; } x; Rc k304[2]; Rc k312; };
extern "C" void fn_000cb8dc(S* s) { for (s64 i = 0; i != 2; i++) { s->x.b[i].clr(); s->x.a[i].clr(); } for (s64 i = 0; i != 2; i++) s->k304[i].clr(); s->k312.clr(); s->k284.clr(); fn_000d8d8c(s->k252); fn_000c3918(s); }
