#include "wkc2_ref.h"

extern "C" { void fn_00bc46a0(void*, int, int); void fn_00bc46b0(void*, int, void*); void fn_00bc46c0(void*, int, int, int, int, int); void fn_00bc4670(void*, int, int, int, int, int, int); void fn_00bc48e0(void*, int); }
struct V_004da60c { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(); virtual void g(); virtual void h(); virtual void i(); virtual Res j(); };
struct T_004da60c { int a, b; V_004da60c* v; };
static inline void tex(void* g, int k, const Res& r) { fn_00bc46b0(g, k, r.p); }
extern "C" void fn_004da60c(T_004da60c* t, void* g) { fn_00bc46a0(g, 5, 1); tex(g, 5, t->v->j()); fn_00bc46c0(g, 5, 0, 2, 2, 1); fn_00bc4670(g, 5, 5, 5, 5, 0, 7); fn_00bc48e0(g, 5); }
// as .fn_004da60c 004da60c
