#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0063ca20 { void* a; void* b; u16 k; X_0063ca20() __asm__("fn_00556538"); ~X_0063ca20() __asm__("fn_00556554"); X_0063ca20(const X_0063ca20& o); };
struct V_0063ca20 { virtual void z0(); virtual void z1(); virtual void z2(); virtual void z3(); virtual void z4(); virtual void z5(); virtual void z6(); virtual void* f(int); };
struct G1a_0063ca20 { char p[272]; void* v; };
struct G1b_0063ca20 { char p[8]; G1a_0063ca20* a; };
struct G1t_0063ca20 { char p[108]; G1b_0063ca20* q; };
extern G1t_0063ca20* G1;
struct E { int a; u32 b; int c; }; struct T_0063ca20 { char p[192]; E e[4]; char q[214]; u16 k; };
extern "C" { V_0063ca20* fn_003fc9f8(void*, u32); X_0063ca20 fn_00552830(void*); u8 fn_0055b318(X_0063ca20*); u8 fn_00557194(X_0063ca20*); u16 fn_00559934(X_0063ca20*); s8 fn_005636e8(void*, u16, u32); }
extern "C" int fn_0063ca20(T_0063ca20* t) { if (!G1->q) return 0; if (!G1->q->a) return 0; void* c = G1->q->a->v; if (!c) return 0; V_0063ca20* o = fn_003fc9f8(c, t->e[(s16)t->k].b); if (!o) return 0; { X_0063ca20 x; x = fn_00552830(o->f(3)); int r = 0; if (fn_0055b318(&x)) { void* a = x.a; if (!fn_005636e8(a, fn_00559934(&x), 0x4dbd6f9c)) r = fn_00557194(&x); } return r; } }
