extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_005f388c { void* a; void* b; u16 k; X_005f388c() __asm__("fn_00556538"); ~X_005f388c() __asm__("fn_00556554"); X_005f388c(const X_005f388c& o); };
struct V_005f388c { virtual void z0(); virtual void z1(); virtual void z2(); virtual void z3(); virtual void z4(); virtual void z5(); virtual void z6(); virtual void* f(int); };
struct G1a_005f388c { char p[272]; void* v; };
struct G1b_005f388c { char p[8]; G1a_005f388c* a; };
struct G1t_005f388c { char p[108]; G1b_005f388c* q; };
extern G1t_005f388c* G1;
struct T_005f388c { char p[4456]; u16 k; };
extern "C" { V_005f388c* fn_003fd62c(void*, u16, int, int); X_005f388c fn_00552830(void*); u8 fn_0055b318(X_005f388c*); u8 fn_00557194(X_005f388c*); }
extern "C" int fn_005f388c(T_005f388c* t) { if (!G1->q) return 0; if (!G1->q->a) return 0; void* c = G1->q->a->v; if (!c) return 0; V_005f388c* o = fn_003fd62c(c, t->k, 0, 0); if (!o) return 0; { X_005f388c x; x = fn_00552830(o->f(3)); u8 r = 0; if (fn_0055b318(&x)) r = fn_00557194(&x); return r; } }
// as .fn_005f388c 005f388c
