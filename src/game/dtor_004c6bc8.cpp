#include "wkc2_ref.h"

extern "C" { Res fn_00bc49d0(void*, int); void fn_004c84a4(void*, void*, const Res&); }
struct V_004c6bc8 { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(void*); };
struct E1_004c6bc8 { int a; V_004c6bc8* v; int b[3]; };
struct T_004c6bc8 { char p[20]; E1_004c6bc8* e; };
struct G1_004c6bc8 { char p[12]; void* m; };
extern G1_004c6bc8* G_a;
extern "C" void fn_004c6bc8(T_004c6bc8* t, void* s, int i) { V_004c6bc8* v = t->e[i].v; if (v) v->f(s); else fn_004c84a4(G_a->m, s, fn_00bc49d0(s, 0)); }
// as .fn_004c6bc8 004c6bc8
