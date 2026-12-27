#include "wkc2.h"
struct R { int a, b; int st; }; struct P { char z[52]; R* r; }; struct S { char z[8]; void* q; int y; bool on; }; extern "C" { void fn_0036223c(S*, int); void fn_0037e4d8(void*, int); u32 fn_0037a4bc(void*, P*); int fn_0037a3fc(void*, P*);
extern "C" int fn_00369804(S* s, P* p) { if (!s->on) fn_0037a3fc(s->q, p); if (3 == p->r->st && s->on) { fn_0037e4d8(s->q, 330); fn_0037a4bc(s->q, p); } fn_0036223c(s, 3202); return 1; } }
